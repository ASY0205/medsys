from db_helper import get_db_connection, execute_query, is_postgres

def create_tables():
    conn = get_db_connection()
    is_pg = is_postgres()
    id_col = "SERIAL PRIMARY KEY" if is_pg else "INTEGER PRIMARY KEY AUTOINCREMENT"
    
    # Create medicines table
    execute_query(conn, f'''CREATE TABLE IF NOT EXISTS medicines (
        id {id_col},
        name TEXT NOT NULL,
        price REAL,
        company TEXT
    )''')
    
    # Create batches table
    execute_query(conn, f'''CREATE TABLE IF NOT EXISTS batches (
        id {id_col},
        medicine_id INTEGER,
        quantity INTEGER,
        expiry_date TEXT,
        status TEXT DEFAULT 'active',
        FOREIGN KEY (medicine_id) REFERENCES medicines(id)
    )''')
    
    # Create bills table
    execute_query(conn, f'''CREATE TABLE IF NOT EXISTS bills (
        id {id_col},
        total_amount REAL,
        sale_date TEXT
    )''')
    
    # Create sales table
    execute_query(conn, f'''CREATE TABLE IF NOT EXISTS sales (
        id {id_col},
        bill_id INTEGER,
        medicine_id INTEGER,
        batch_id INTEGER,
        quantity_sold INTEGER,
        subtotal REAL,
        FOREIGN KEY (bill_id) REFERENCES bills(id),
        FOREIGN KEY (medicine_id) REFERENCES medicines(id),
        FOREIGN KEY (batch_id) REFERENCES batches(id)
    )''')
    
    # Check if empty before inserting sample data
    count = execute_query(conn, 'SELECT COUNT(*) as cnt FROM medicines', fetch_mode='one')
    count_val = count['cnt']
    
    if count_val == 0:
        execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES ('Paracetamol', 50, 'Cipla')")
        execute_query(conn, "INSERT INTO medicines (name, price, company) VALUES ('Crocin', 45, 'GSK')")
        
        # Insert sample batches: Assuming ids are 1 and 2
        meds = execute_query(conn, "SELECT id, name FROM medicines ORDER BY id LIMIT 2", fetch_mode='all')
        if meds and len(meds) >= 2:
            m1 = meds[0]['id'] if type(meds[0]) is dict else meds[0]['id']
            m2 = meds[1]['id'] if type(meds[1]) is dict else meds[1]['id']
            
            execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m1, 5, '2022-01-01'))
            execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m1, 10, '2026-06-30'))
            execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m1, 50, '2027-12-31'))
            execute_query(conn, "INSERT INTO batches (medicine_id, quantity, expiry_date, status) VALUES (?, ?, ?, 'active')", (m2, 20, '2026-10-15'))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_tables()
    print("Database and tables created successfully!")

