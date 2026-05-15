# 🏥 MedSys — Medical Inventory Management System

A simple yet powerful medical store inventory system built with **Python Flask** and **SQLite**. Designed to manage medicines, track batches, record sales using FEFO logic, and generate PDF invoices.

---

## 📋 Features

- ✅ Add / Delete Medicines
- ✅ Batch-wise stock tracking (multiple batches per medicine)
- ✅ **FEFO Logic** — First Expired, First Out stock deduction
- ✅ Multi-item POS Billing (Cart-based)
- ✅ Auto PDF Invoice generation
- ✅ Dump expired stock with one click
- ✅ Dashboard with low stock alerts
- ✅ Sales history with bill breakdown

---

## 🛠️ Technology Stack

| Layer      | Technology         |
|------------|--------------------|
| Frontend   | HTML, CSS, JavaScript |
| Backend    | Python Flask       |
| Database   | SQLite             |

---

## 🗄️ Database Schema

### Table 1: `medicines`
| Column  | Type    | Description         |
|---------|---------|---------------------|
| id      | INTEGER | Primary Key         |
| name    | TEXT    | Medicine name       |
| price   | REAL    | Price per unit      |
| company | TEXT    | Manufacturer name   |

### Table 2: `batches`
| Column      | Type    | Description                    |
|-------------|---------|--------------------------------|
| id          | INTEGER | Primary Key                    |
| medicine_id | INTEGER | FK → medicines.id              |
| quantity    | INTEGER | Stock in this batch            |
| expiry_date | TEXT    | Expiry date (YYYY-MM-DD)       |
| status      | TEXT    | active / dumped                |

### Table 3: `bills`
| Column       | Type    | Description        |
|--------------|---------|--------------------|
| id           | INTEGER | Primary Key        |
| total_amount | REAL    | Bill total         |
| sale_date    | TEXT    | Date of sale       |

### Table 4: `sales`
| Column        | Type    | Description              |
|---------------|---------|--------------------------|
| id            | INTEGER | Primary Key              |
| bill_id       | INTEGER | FK → bills.id            |
| medicine_id   | INTEGER | FK → medicines.id        |
| batch_id      | INTEGER | FK → batches.id          |
| quantity_sold | INTEGER | Units sold               |
| subtotal      | REAL    | quantity × price         |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip

### Step 1: Clone the repository
```bash
git clone https://github.com/faisalkhan119/medsys.git
cd medsys
```

### Step 2: Install dependencies
```bash
pip install flask
```

### Step 3: Run the application
```bash
python app.py
```

### Step 4: Open in browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
medsys/
│
├── app.py              # Main Flask application
├── database.py         # DB initialization
├── database.db         # SQLite database (auto-created)
├── README.md           # This file
│
├── templates/          # HTML templates
│   ├── base.html       # Base layout
│   ├── index.html      # Dashboard
│   ├── medicines.html  # Medicine management
│   ├── sales.html      # POS / billing
│   └── invoice.html    # Invoice / PDF view
│
└── static/             # Frontend assets
    ├── style.css       # Stylesheet
    └── script.js       # JavaScript
```

---

## 📊 How to Use

### ➕ Add a Medicine
1. Go to **Medicines** page
2. Fill the form: Name, Price, Company, Quantity, Expiry Date
3. Click **Add Medicine**

### 💊 Add More Stock (New Batch)
1. On **Medicines** page, click **Add Batch** next to any medicine
2. Enter quantity and new expiry date

### 🛒 Make a Sale
1. Go to **Sales** page
2. Select medicines and enter quantities in the cart
3. Click **Complete Sale**
4. Invoice is generated automatically (PDF download available)

### 🗑️ Dump Expired Stock
1. Go to **Medicines** page
2. If expired batches exist, click **Dump Expired Stock** button

---

## 🧠 FEFO Logic

> **First Expired, First Out** — When a sale is made, stock is deducted from the batch with the **earliest expiry date** first. This ensures medicines close to expiry are sold before newer ones.

---

## 👨‍💻 Developer

- **GitHub:** [faisalkhan119](https://github.com/faisalkhan119)
- **Project:** MedSys — DBMS Course Project

---

## 📚 DBMS Concepts Demonstrated

| Concept            | Implementation                           |
|--------------------|------------------------------------------|
| Tables & Relations | 4 tables with Foreign Keys               |
| CRUD Operations    | Create, Read, Delete on medicines/sales  |
| JOIN Queries       | Sales joined with medicines & batches    |
| FEFO Logic         | Batch sorted by expiry_date ASC          |
| Transactions       | Rollback on sale failure                 |
| Normalization      | 3NF — no data redundancy                 |
