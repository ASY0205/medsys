from db_helper import get_db_connection, execute_query
import datetime

conn = get_db_connection()

# Clear existing sample data (keep real data safe by only inserting if empty)
row = execute_query(conn, "SELECT COUNT(*) as cnt FROM medicines", fetch_mode='one')
med_count = row['cnt']

if med_count == 0:
    print("Adding sample data...")
    
    # Medicines
    m1 = execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)", ('Paracetamol 500mg', 5.50, 'Cipla'), return_id=True)
    m2 = execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)", ('Amoxicillin 250mg', 12.00, 'Sun Pharma'), return_id=True)
    m3 = execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)", ('Crocin Advance', 9.00, 'GSK'), return_id=True)
    m4 = execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)", ('Azithromycin 500mg', 45.00, 'Lupin'), return_id=True)
    m5 = execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES (?, ?, ?)", ('Metformin 500mg', 3.50, 'Torrent'), return_id=True)

    # Batches
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m1, 200, '2026-12-31'))
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m1, 150, '2027-06-30'))
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m2, 80, '2026-08-15'))
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m3, 7, '2026-03-01'))  # low stock
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m4, 60, '2025-12-31'))
    execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m5, 5, '2027-01-01'))   # low stock

    # Bills + Sales
    today = datetime.datetime.now().strftime('%Y-%m-%d')
    
    # Bill 1
    bill1 = execute_query(conn, "INSERT INTO bills (total_amount, sale_date) VALUES (?, ?)", (82.00, '2026-04-01'), return_id=True)
    b1_id = execute_query(conn, "SELECT id FROM batches WHERE medicine_id=?", (m1,), fetch_mode='one')['id']
    b2_id = execute_query(conn, "SELECT id FROM batches WHERE medicine_id=?", (m2,), fetch_mode='one')['id']
    execute_query(conn, "INSERT INTO sales (bill_id, medicine_id, batch_id, quantity_sold, subtotal) VALUES (?, ?, ?, ?, ?)", (bill1, m1, b1_id, 10, 55.00))
    execute_query(conn, "INSERT INTO sales (bill_id, medicine_id, batch_id, quantity_sold, subtotal) VALUES (?, ?, ?, ?, ?)", (bill1, m2, b2_id, 2, 24.00))
    execute_query(conn, "UPDATE batches SET quantity = quantity - 10 WHERE id = ?", (b1_id,))
    execute_query(conn, "UPDATE batches SET quantity = quantity - 2 WHERE id = ?", (b2_id,))

    # Bill 2
    bill2 = execute_query(conn, "INSERT INTO bills (total_amount, sale_date) VALUES (?, ?)", (135.00, '2026-04-05'), return_id=True)
    b4_id = execute_query(conn, "SELECT id FROM batches WHERE medicine_id=?", (m4,), fetch_mode='one')['id']
    execute_query(conn, "INSERT INTO sales (bill_id, medicine_id, batch_id, quantity_sold, subtotal) VALUES (?, ?, ?, ?, ?)", (bill2, m4, b4_id, 3, 135.00))
    execute_query(conn, "UPDATE batches SET quantity = quantity - 3 WHERE id = ?", (b4_id,))

    conn.commit()
    print("[OK] Sample data added successfully!")
else:
    print(f"[INFO] Database already has {med_count} medicines. Skipping sample data insertion.")

conn.close()
