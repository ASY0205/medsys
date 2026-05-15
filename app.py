from flask import Flask, render_template, request, redirect, url_for
import datetime
from database import create_tables
from db_helper import get_db_connection, execute_query

app = Flask(__name__)

db_initialized = False

@app.before_request
def initialize_database():
    global db_initialized
    if not db_initialized:
        try:
            conn = get_db_connection()
            try:
                # Check if medicines table exists
                execute_query(conn, "SELECT 1 FROM medicines LIMIT 1", fetch_mode='one')
                db_initialized = True
            except Exception:
                # Table does not exist (UndefinedTable) or other error
                conn.rollback() # Clear faulty transaction
                create_tables()
                db_initialized = True
            finally:
                conn.close()
        except Exception as e:
            print(f"DB Error on before_request: {e}")
            pass # Let the route handle the error and crash if DB is truly down

@app.route('/')
def index():
    conn = get_db_connection()
    medicines = execute_query(conn, '''
        SELECT m.id, m.name, m.price, m.company, COALESCE(SUM(b.quantity), 0) as quantity 
        FROM medicines m 
        LEFT JOIN batches b ON m.id = b.medicine_id AND b.status = 'active'
        GROUP BY m.id
    ''', fetch_mode='all')
    
    total_medicines = len(medicines)
    low_stock = sum(1 for med in medicines if med['quantity'] < 10)
    
    conn.close()
    return render_template('index.html', total=total_medicines, low_stock=low_stock)

@app.route('/medicines')
def medicines():
    conn = get_db_connection()
    # Explicitly including all selected columns in GROUP BY for strict SQL environments
    medicines = execute_query(conn, '''
        SELECT m.id, m.name, m.price, m.company, COALESCE(SUM(b.quantity), 0) as total_quantity
        FROM medicines m 
        LEFT JOIN batches b ON m.id = b.medicine_id AND b.status = 'active'
        GROUP BY m.id, m.name, m.price, m.company
    ''', fetch_mode='all')
    
    batches = execute_query(conn, "SELECT * FROM batches WHERE status = 'active' ORDER BY expiry_date ASC", fetch_mode='all')
    
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    count_row = execute_query(conn, "SELECT COUNT(*) as cnt FROM batches WHERE expiry_date < ? AND status = 'active' AND quantity > 0", (today,), fetch_mode='one')
    
    # More robust logic to extract count value
    expired_count = 0
    if count_row:
        try:
            expired_count = count_row['cnt']
        except (KeyError, TypeError, IndexError):
            try:
                expired_count = count_row[0]
            except (IndexError, TypeError):
                expired_count = 0

    conn.close()
    return render_template('medicines.html', medicines=medicines, batches=batches, expired_count=expired_count, today=today)

@app.route('/add-medicine', methods=['POST'])
def add_medicine():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        company = request.form['company']
        quantity = request.form['quantity']
        expiry_date = request.form['expiry_date']
        
        conn = get_db_connection()
        med_id = execute_query(conn, 'INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)', (name, price, company), return_id=True)
        execute_query(conn, 'INSERT INTO batches (medicine_id, quantity, expiry_date) VALUES (?, ?, ?)', (med_id, quantity, expiry_date))
        conn.commit()
        conn.close()
        return redirect(url_for('medicines'))

@app.route('/add-batch/<int:medicine_id>', methods=['POST'])
def add_batch(medicine_id):
    if request.method == 'POST':
        quantity = request.form['quantity']
        expiry_date = request.form['expiry_date']
        conn = get_db_connection()
        execute_query(conn, 'INSERT INTO batches (medicine_id, quantity, expiry_date) VALUES (?, ?, ?)', (medicine_id, quantity, expiry_date))
        conn.commit()
        conn.close()
        return redirect(url_for('medicines'))

@app.route('/dump-expired', methods=['POST'])
def dump_expired():
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    conn = get_db_connection()
    execute_query(conn, "UPDATE batches SET status = 'dumped', quantity = 0 WHERE expiry_date < ? AND status = 'active' AND quantity > 0", (today,))
    conn.commit()
    conn.close()
    return redirect(url_for('medicines'))

@app.route('/delete-medicine/<int:id>', methods=['POST'])
def delete_medicine(id):
    conn = get_db_connection()
    execute_query(conn, 'DELETE FROM batches WHERE medicine_id = ?', (id,))
    execute_query(conn, 'DELETE FROM medicines WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('medicines'))

@app.route('/sales')
def sales():
    conn = get_db_connection()
    medicines = execute_query(conn, '''
        SELECT m.id, m.name, m.price, COALESCE(SUM(b.quantity), 0) as quantity 
        FROM medicines m 
        LEFT JOIN batches b ON m.id = b.medicine_id AND b.status = 'active'
        GROUP BY m.id
    ''', fetch_mode='all')
    
    bills_data = execute_query(conn, 'SELECT * FROM bills ORDER BY id DESC', fetch_mode='all')
    
    bills_with_items = []
    for bill in bills_data:
        bill_id = bill['id']
        items = execute_query(conn, '''
            SELECT medicines.name, SUM(sales.quantity_sold) as quantity_sold, SUM(sales.subtotal) as subtotal 
            FROM sales 
            JOIN medicines ON sales.medicine_id = medicines.id
            WHERE sales.bill_id = ?
            GROUP BY medicines.id
        ''', (bill_id,), fetch_mode='all')
        
        bills_with_items.append({
            'id': bill['id'],
            'total_amount': bill['total_amount'],
            'sale_date': bill['sale_date'],
            'items': items
        })
        
    conn.close()
    return render_template('sales.html', medicines=medicines, bills=bills_with_items)

@app.route('/make-sale', methods=['POST'])
def make_sale():
    if request.method == 'POST':
        data = request.json
        cart = data.get('cart', [])
        total_amount = data.get('total_amount', 0)
        
        if not cart:
            return {'success': False, 'message': 'Cart is empty'}, 400
            
        sale_date = datetime.datetime.now().strftime("%Y-%m-%d")
        conn = get_db_connection()
        
        try:
            bill_id = execute_query(conn, 'INSERT INTO bills (total_amount, sale_date) VALUES (?, ?)', (total_amount, sale_date), return_id=True)
            
            for item in cart:
                medicine_id = item['medicine_id']
                rem_qty = int(item['quantity'])
                price_per = float(item['price'])
                
                row = execute_query(conn, "SELECT COALESCE(SUM(quantity), 0) as qty FROM batches WHERE medicine_id = ? AND status = 'active'", (medicine_id,), fetch_mode='one')
                total_stock = row['qty']
                if total_stock < rem_qty:
                    raise Exception(f"Not enough stock for {item['name']}")
                
                active_batches = execute_query(conn, "SELECT * FROM batches WHERE medicine_id = ? AND status = 'active' AND quantity > 0 ORDER BY expiry_date ASC", (medicine_id,), fetch_mode='all')
                
                for b in active_batches:
                    if rem_qty <= 0: break
                    b_id = b['id']
                    b_qty = b['quantity']
                    
                    take = min(rem_qty, b_qty)
                    rem_qty -= take
                    
                    execute_query(conn, 'INSERT INTO sales (bill_id, medicine_id, batch_id, quantity_sold, subtotal) VALUES (?, ?, ?, ?, ?)',
                                 (bill_id, medicine_id, b_id, take, take * price_per))
                                 
                    execute_query(conn, 'UPDATE batches SET quantity = quantity - ? WHERE id = ?', (take, b_id))
                                 
            conn.commit()
            return {'success': True, 'message': 'Bill generated successfully!', 'bill_id': bill_id}
        except Exception as e:
            conn.rollback()
            return {'success': False, 'message': str(e)}, 500
        finally:
            conn.close()

@app.route('/invoice/<int:bill_id>')
def invoice(bill_id):
    conn = get_db_connection()
    bill_data = execute_query(conn, 'SELECT * FROM bills WHERE id = ?', (bill_id,), fetch_mode='one')
    
    if not bill_data:
        conn.close()
        return "Bill not found", 404
        
    items = execute_query(conn, '''
        SELECT medicines.name, SUM(sales.quantity_sold) as quantity_sold, SUM(sales.subtotal) as subtotal, medicines.price
        FROM sales 
        JOIN medicines ON sales.medicine_id = medicines.id
        WHERE sales.bill_id = ?
        GROUP BY medicines.id
    ''', (bill_id,), fetch_mode='all')
    
    conn.close()
    return render_template('invoice.html', bill=bill_data, items=items)

@app.route('/keep-alive')
def keep_alive():
    return {"status": "alive", "message": "Server is awake"}, 200

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
