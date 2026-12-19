# Python Programming Practical Assignment

**Name:** Vaibhav Sharma  
**Roll Number / ERP:** RU-25-11568

This repository contains ten Python practical programs: exactly two from each of the five units. Sample data is fictional and included with the generated output files.

## Questions attempted

| Unit | Question 1 | Question 2 |
| --- | --- | --- |
| Unit 1 | 1.2 – Text Forensics & Password Policy Auditor | 1.3 – Immutable Student Gradebook Analytics |
| Unit 2 | 2.2 – Functional Data Pipeline & Recursive Toolkit | 2.3 – Fault-Tolerant Scientific Calculator & Logger |
| Unit 3 | 3.1 – Multi-Account Banking Application | 3.2 – University Employee & Payroll System |
| Unit 4 | 4.1 – Multi-File Log Analyzer & Report Generator | 4.2 – Structured Data ETL Pipeline |
| Unit 5 | 5.1 – End-to-End Sales Data Cleaning & Aggregation | 5.2 – Multi-Chart Student Performance Report |

## Setup

Use Python 3.10 or newer. Install the external libraries required for Unit 5:

```bash
python -m pip install -r requirements.txt
```

Run any practical from the repository root, for example:

```bash
python Unit_1/Q1_2.py
python Unit_4/Q4_1.py
python Unit_5/Q5_2.py
```

Units 1–3 demonstrate core Python concepts; Q1.2, Q1.3, Q2.2, Q2.3 and Q3.1 use interactive input. Q3.2 uses fictional employee data. Units 4 and 5 generate output files in their respective folders. Q4.1 appends an audit entry on each run.

## Output files

- Unit_4: server.log, report.txt, audit.txt, students.csv, students.json, students.xml, students.html.
- Unit_5: sales_raw.csv, sales_cleaned.csv, sales_summary.csv, sales_statistics.txt, student_performance.csv, bar_chart.png, pie_chart.png, histogram.png.

## Assumptions

- Student grades: A >=90, B >=75, C >=60, D >=40, otherwise F. Pass-all-subjects threshold: 40 in each subject.
- Password policy score evaluates only the five assignment rules; it is not a comprehensive security guarantee. Use fictional sample passwords.
- The functional pipeline uses a sample 10% discount; binary search reports the index in the sorted list.
- Calculator trigonometric input is in degrees, logarithms are base 10.
- Banking uses simulated accounts only, 6–12 ASCII digits for account numbers, and a demonstration rate of 4%.
- The payroll report uses fictional staff data, fixed allowance amounts and a fractional intern attendance factor.
- ETL reports use a minimum score of 60 and calculate summary statistics on the entire source dataset.
- The largest grade category is exploded in the pie chart.

## Repository layout

Each unit folder contains the two attempted Python source files and its supporting files, where applicable.
