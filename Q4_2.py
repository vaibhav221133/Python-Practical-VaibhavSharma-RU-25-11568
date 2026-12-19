# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import Counter
from statistics import mean
from html import escape
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FIELDS = ["ID", "Name", "Branch", "Score", "Status"]
THRESHOLD = 60


def make_sample_csv():
    records = [
        (1, "Aarav", "CSE", 88, "Active"),
        (2, "Diya", "ECE", 72, "Active"),
        (3, "Ishaan", "CSE", 49, "Active"),
        (4, "Kavya", "ME", 65, "Active"),
        (5, "Rohan", "ECE", 91, "Active"),
        (6, "Meera", "CSE", 57, "Active"),
        (7, "Arjun", "ME", 78, "Active"),
        (8, "Anaya", "ECE", 85, "Active"),
        (9, "Vihaan", "CSE", 94, "Active"),
        (10, "Sia", "ME", 42, "Active"),
        (11, "Nisha", "CSE", 69, "Active"),
        (12, "Kabir", "ECE", 81, "Active"),
    ]
    with (FOLDER / "students.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        writer.writerows(records)


def read_records():
    with (FOLDER / "students.csv").open("r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))
    for record in records:
        record["ID"] = int(record["ID"])
        record["Score"] = float(record["Score"])
    return records


def export_records(records, summary):
    with (FOLDER / "students.json").open("w", encoding="utf-8") as file:
        json.dump({"summary": summary, "filtered_records": records}, file, indent=4)

    root = ET.Element("StudentReport", threshold=str(THRESHOLD))
    summary_node = ET.SubElement(root, "Summary")
    for key in ("mean", "min", "max", "total_records", "filtered_count"):
        ET.SubElement(summary_node, key).text = str(summary[key])
    groups = ET.SubElement(summary_node, "GroupCounts")
    for branch, count in summary["count_per_branch"].items():
        ET.SubElement(groups, "Branch", name=branch).text = str(count)
    for record in records:
        student = ET.SubElement(root, "Student")
        for key, value in record.items():
            ET.SubElement(student, key).text = str(value)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(FOLDER / "students.xml", encoding="utf-8", xml_declaration=True)

    headings = "".join(f"<th>{escape(key)}</th>" for key in FIELDS)
    rows = "".join("<tr>" + "".join(
        f"<td>{escape(str(record[key]))}</td>" for key in FIELDS) + "</tr>"
        for record in records)
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>Student ETL Report</title>
<style>
body {{font:16px Arial,sans-serif; background:#f3f6fb; color:#182b45; margin:40px;}}
table {{border-collapse:collapse; width:100%; max-width:900px; background:white;}}
th,td {{border:1px solid #cbd5e1; padding:12px; text-align:left;}}
th {{background:#182b45; color:white;}}
tr:nth-child(even) {{background:#eef4fa;}}
</style></head><body>
<h1>Student ETL Report</h1>
<p>Score threshold: {THRESHOLD} | Mean: {summary['mean']:.2f}
| Minimum: {summary['min']} | Maximum: {summary['max']}</p>
<p>Records retained: {len(records)} of {summary['total_records']}</p>
<p>Counts by branch: {escape(str(summary['count_per_branch']))}</p>
<table><thead><tr>{headings}</tr></thead><tbody>{rows}</tbody></table>
</body></html>"""
    (FOLDER / "students.html").write_text(html, encoding="utf-8")


def main():
    if not (FOLDER / "students.csv").exists():
        make_sample_csv()
    records = read_records()
    scores = [r["Score"] for r in records]
    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    summary = {
        "mean": round(mean(scores), 2),
        "min": min(scores), "max": max(scores),
        "total_records": len(records),
        "count_per_branch": dict(Counter(r["Branch"] for r in records)),
        "filtered_count": len(filtered),
    }
    export_records(filtered, summary)
    print(json.dumps(summary, indent=4))
    print("Exported students.json, students.xml and students.html")


if __name__ == "__main__":
    main()
