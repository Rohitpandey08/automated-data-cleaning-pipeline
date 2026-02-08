# Automated Data Cleaning Pipeline (Python)

A production-style Python automation pipeline that cleans raw Excel and CSV files and generates analysis-ready datasets with schema validation.

This project focuses on **automation, data quality, and real-world workflows**, moving beyond notebooks into reusable CLI-based data processing.

---

## 🚀 Features

- Supports **Excel (.xlsx)** and **CSV (.csv)** files  
- Folder-based automation (no file renaming required)  
- Column name normalization (case, spaces, formatting)  
- Column alias mapping to handle inconsistent schemas  
- Required column validation (fail-fast mechanism)  
- Removes duplicate records and empty rows  
- Standardizes text, numeric, and date fields  
- Generates clean output files without modifying raw data  

---

## 📂 Project Structure

automated-data-cleaning-pipeline/
│
├── input_data/ # Raw input files (Excel / CSV)
├── output_data/ # Cleaned output files
├── notebook/ # Jupyter notebook used for exploration
├── clean_data.py # Main automation script
├── requirements.txt
└── README.md


---

## ⚙️ How It Works

1. Place any Excel or CSV file into the `input_data/` folder  
2. Run the Python script from the command line  
3. Cleaned files are generated in the `output_data/` folder  

Raw input files are **never modified**.

---

## ▶️ How to Run

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt

2️⃣ Run the automation
python clean_data.py

🧠 Data Quality Safeguards

The pipeline enforces a required schema:

order_id
customer_name
product
sales_amount
order_date
region


If any input file is missing required columns, the script fails fast with a clear error message.
This prevents silent data issues and ensures reliable downstream analysis.

🔁 Column Mapping Example

The script automatically standardizes inconsistent column names:

Raw Column Name	Standardized Name
OrderID	order_id
Cust_Name	customer_name
Amount	sales_amount
Date	order_date
Area	region

🛠️ Tech Stack

Python

Pandas

OpenPyXL

CLI (PowerShell / Command Prompt)

💼 Use Cases

Cleaning operational Excel reports

Preparing CSV exports from systems or APIs

Generating analysis-ready data for Power BI / Tableau

Demonstrating real-world data automation skills

📌 Key Learning Outcomes

Building automation outside Jupyter notebooks

Handling inconsistent schemas safely

Preventing silent data quality issues

Designing reusable, scalable data pipelines


👤 Author

Rohit
