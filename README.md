# Python Programming Practicals

**Name:** Divyansh Sahariya
**Roll No:** RU-25-10485

## Questions Attempted

| Unit | Topic | Questions Attempted |
|------|-------|---------------------|
| Unit 1 | Python Fundamentals, Strings & Tuples | **1.2**, **1.3** |
| Unit 2 | Python Collections, Modules & Functions | **2.1**, **2.3** |
| Unit 3 | Object-Oriented Programming in Python | **3.1**, **3.2** |
| Unit 4 | File Handling & Introduction to NumPy | **4.1**, **4.2** |
| Unit 5 | Data Manipulation & Visualization (Pandas & Matplotlib) | **5.2**, **5.3** |

## Folder Structure

```
├── README.md
├── Unit_1/
│   ├── Q1_2_text_forensics_password_auditor.py
│   └── Q1_3_student_gradebook_tuples.py
├── Unit_2/
│   ├── billing_utils.py                  (helper module for 2.1)
│   ├── Q2_1_retail_billing_system.py
│   └── Q2_3_scientific_calculator_logger.py
├── Unit_3/
│   ├── Q3_1_banking_application.py
│   └── Q3_2_employee_payroll_system.py
├── Unit_4/
│   ├── Q4_1_log_analyzer.py              -> server.log, report.txt, audit.txt
│   ├── Q4_2_csv_json_xml_etl.py          -> students.csv, .json, .xml, .html
│   └── (generated input/output files)
└── Unit_5/
    ├── Q5_2_student_performance_charts.py -> bar / pie / histogram .png
    ├── Q5_3_business_dashboard.py         -> dashboard.png
    └── (generated .csv and .png files)
```

## How to Run

Requires Python 3.9+. Unit 5 needs `numpy`, `pandas` and `matplotlib`:

```
pip install numpy pandas matplotlib
```

Run any program from the repository root, e.g.

```
python Unit_1/Q1_2_text_forensics_password_auditor.py
```

For 2.1, run it from inside `Unit_2` (or the root) so that `billing_utils.py` can be imported:

```
cd Unit_2
python Q2_1_retail_billing_system.py
```

Programs in Unit 4 and Unit 5 save their output files in their own unit folder.
