# Product Requirements Document (PRD)
## Simple Medical Store Inventory System

---

## 1. Project Overview

### 1.1 Purpose
Bahut hi basic inventory system jo sirf medicines ko track kare aur sales record kare.

### 1.2 Technology Stack
**Frontend:**
- HTML
- CSS (simple styling)
- JavaScript (basic)

**Backend:**
- Python Flask (sabse easy)

**Database:**
- SQLite (installation ki zarurat nahi)

---

## 2. Features (Sirf 3 Main Features)

### Feature 1: Medicine Management
**Kya karenge:**
- Medicine add karna
- Medicine list dekhna
- Medicine delete karna

**Fields (sirf 5):**
- Medicine Name
- Price
- Quantity
- Expiry Date
- Company Name

---

### Feature 2: Sales Entry
**Kya karenge:**
- Medicine bechna (sale record karna)
- Stock automatically kam ho jayegi

**Fields (sirf 3):**
- Medicine select karo
- Quantity kitni biki
- Date

---

### Feature 3: View Reports
**Kya dikhayenge:**
- All medicines ki list
- Low stock medicines (jinka stock 10 se kam)
- All sales history

---

## 3. Database (Sirf 2 Tables)

```sql
-- Table 1: Medicines
CREATE TABLE medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL,
    quantity INTEGER,
    expiry_date TEXT,
    company TEXT
);

-- Table 2: Sales
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    quantity_sold INTEGER,
    sale_date TEXT,
    FOREIGN KEY (medicine_id) REFERENCES medicines(id)
);
```

---

## 4. Pages (Sirf 3 Pages)

### Page 1: Home / Dashboard
**Dikhayenge:**
- Total medicines count
- Low stock alert
- Button: Add Medicine
- Button: Make Sale

---

### Page 2: Medicines Page
**Table mein dikhayenge:**
| Name | Price | Quantity | Expiry | Company | Action |
|------|-------|----------|--------|---------|--------|
| Paracetamol | 50 | 100 | 2025-12-31 | XYZ | Delete |

**Upar form:**
- Add New Medicine form

---

### Page 3: Sales Page
**Form:**
- Select Medicine (dropdown)
- Enter Quantity
- Submit button

**Niche table:**
- All sales history

---

## 5. API Endpoints (Bahut Simple)

```
# Medicines
GET  /medicines           - Sab medicines dikha do
POST /add-medicine        - Nayi medicine add karo
POST /delete-medicine     - Medicine delete karo

# Sales
POST /make-sale          - Sale record karo
GET  /sales              - Sab sales dikha do

# Dashboard
GET  /dashboard-stats    - Total count aur low stock
```

---

## 6. Project Structure

```
medical-store/
│
├── app.py                 # Main Flask file
├── database.db            # SQLite database (auto-create)
│
├── templates/             # HTML files
│   ├── index.html        # Dashboard
│   ├── medicines.html    # Medicine page
│   └── sales.html        # Sales page
│
├── static/               # CSS/JS files
│   ├── style.css         # Simple styling
│   └── script.js         # Basic JS
│
└── README.md             # Installation guide
```

---

## 7. Simplified Flow

### Add Medicine Flow:
1. Form fill karo (name, price, quantity, expiry, company)
2. Submit button dabao
3. Database mein save ho gaya
4. Page refresh, list mein dikh gaya

### Make Sale Flow:
1. Dropdown se medicine select karo
2. Quantity enter karo
3. Submit karo
4. Sales table mein entry
5. Medicine ki quantity automatically kam ho gayi

---

## 8. Sample Data (Testing ke liye)

```sql
-- Sample medicines
INSERT INTO medicines VALUES (1, 'Paracetamol', 50, 100, '2025-12-31', 'Cipla');
INSERT INTO medicines VALUES (2, 'Crocin', 45, 5, '2024-06-30', 'GSK');
INSERT INTO medicines VALUES (3, 'Amoxicillin', 120, 50, '2025-03-15', 'Sun Pharma');

-- Sample sales
INSERT INTO sales VALUES (1, 1, 10, '2024-01-15');
INSERT INTO sales VALUES (2, 2, 2, '2024-01-16');
```

---

## 9. Development Steps (Easy)

### Day 1-2: Database Setup
```python
# database.py
import sqlite3

def create_tables():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS medicines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL,
        quantity INTEGER,
        expiry_date TEXT,
        company TEXT
    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medicine_id INTEGER,
        quantity_sold INTEGER,
        sale_date TEXT,
        FOREIGN KEY (medicine_id) REFERENCES medicines(id)
    )''')
    
    conn.commit()
    conn.close()
```

### Day 3-4: Backend (Flask Routes)
```python
# app.py (basic structure)
from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date

app = Flask(__name__)

# Home page
@app.route('/')
def index():
    # Dashboard stats dikhana
    pass

# Medicine list
@app.route('/medicines')
def medicines():
    # Sari medicines dikha do
    pass

# Add medicine
@app.route('/add-medicine', methods=['POST'])
def add_medicine():
    # Form data lo aur database mein save karo
    pass

# Make sale
@app.route('/make-sale', methods=['POST'])
def make_sale():
    # Sale record karo aur stock update karo
    pass
```

### Day 5-6: Frontend (Simple HTML)
```html
<!-- index.html (basic) -->
<!DOCTYPE html>
<html>
<head>
    <title>Medical Store</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>Medical Store Dashboard</h1>
    
    <div class="stats">
        <p>Total Medicines: {{ total }}</p>
        <p>Low Stock Items: {{ low_stock }}</p>
    </div>
    
    <a href="/medicines">Manage Medicines</a>
    <a href="/sales">Make Sale</a>
</body>
</html>
```

### Day 7: Testing & Documentation

---

## 10. Minimal UI Design

### Colors (Simple):
- Background: White (#FFFFFF)
- Buttons: Blue (#007bff)
- Alerts: Red (#dc3545)
- Text: Black (#000000)

### Layout:
- Center aligned
- Maximum width: 1000px
- Simple table borders
- Basic padding/margins

---

## 11. What You'll Learn (DBMS Concepts)

✅ **Tables & Relationships** - Foreign Key use kiya  
✅ **CRUD Operations** - Create, Read, Update, Delete  
✅ **Queries** - SELECT, INSERT, DELETE  
✅ **Joins** - Sales aur Medicines ko join karke data lana  
✅ **Triggers/Logic** - Stock update automatically  
✅ **Normalization** - Basic 2NF/3NF  

---

## 12. Installation (1-2-3 Steps)

```bash
# Step 1: Install Python (agar nahi hai)

# Step 2: Install Flask
pip install flask

# Step 3: Run project
python app.py

# Step 4: Browser mein open karo
http://localhost:5000
```

---

## 13. Deliverables (Kya submit karoge)

1. **Code folder** - Sari files
2. **database.db file** - Sample data ke saath
3. **Screenshots** - 3-4 pages ke
4. **1-page documentation** - Kaise chalana hai
5. **ER Diagram** - 2 tables ka simple diagram

---

## 14. Success Criteria (Minimum)

✅ Medicine add ho rahi hai  
✅ Medicine list dikh rahi hai  
✅ Sale record ho rahi hai  
✅ Stock automatically update ho raha hai  
✅ Low stock alert aa raha hai  
✅ Code run ho raha hai bina error ke  

---

## 15. Time Required

- **Total: 7-10 days**
- Daily 2-3 hours kaam karo
- Asaan aur complete ho jayega

---

**Yeh bahut hi simple version hai. Agar aur bhi easy chahiye to bataiye!**