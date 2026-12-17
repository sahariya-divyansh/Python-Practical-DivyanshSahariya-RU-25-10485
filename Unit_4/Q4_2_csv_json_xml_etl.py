# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
JSON_FILE = os.path.join(BASE, "students_filtered.json")
XML_FILE = os.path.join(BASE, "students_filtered.xml")
HTML_FILE = os.path.join(BASE, "students_report.html")

THRESHOLD = 70      # students with score >= 70 go into the output files

SAMPLE = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav Sharma", "CSE", 88, "Active"],
    [2, "Isha Patel", "ECE", 74, "Active"],
    [3, "Rohan Gupta", "ME", 59, "Active"],
    [4, "Sneha Reddy", "CSE", 92, "Active"],
    [5, "Vikram Singh", "CE", 66, "Inactive"],
    [6, "Ananya Das", "ECE", 81, "Active"],
    [7, "Kabir Khan", "ME", 71, "Active"],
    [8, "Meera Iyer", "CSE", 77, "Active"],
    [9, "Arjun Yadav", "CE", 48, "Inactive"],
    [10, "Pooja Kumari", "ECE", 69, "Active"],
    [11, "Nikhil Jain", "CSE", 95, "Active"],
    [12, "Tanvi Bhatt", "ME", 83, "Active"],
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        csv.writer(f).writerows(SAMPLE)
    print(f"Created {os.path.basename(CSV_FILE)} with {len(SAMPLE) - 1} records")


def read_csv():
    records = []
    with open(CSV_FILE, "r", newline="") as f:
        for row in csv.DictReader(f):
            row["ID"] = int(row["ID"])
            row["Score"] = float(row["Score"])
            records.append(row)
    return records


def summary(records):
    scores = [r["Score"] for r in records]
    groups = {}
    for r in records:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    per_group = {}
    for g, vals in sorted(groups.items()):
        per_group[g] = {
            "count": len(vals),
            "mean": round(sum(vals) / len(vals), 2),
            "min": min(vals),
            "max": max(vals),
        }
    return {
        "total_records": len(records),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "by_branch": per_group,
    }


def to_json(filtered, stats):
    data = {
        "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "threshold": THRESHOLD,
        "summary": stats,
        "records": filtered,
    }
    with open(JSON_FILE, "w") as f:
        json.dump(data, f, indent=4)


def to_xml(filtered, stats):
    root = ET.Element("students", threshold=str(THRESHOLD), count=str(len(filtered)))
    for r in filtered:
        st = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(st, key.lower()).text = str(r[key])
    summ = ET.SubElement(root, "summary")
    for branch, s in stats["by_branch"].items():
        ET.SubElement(summ, "branch", name=branch, count=str(s["count"]),
                      mean=str(s["mean"]), min=str(s["min"]), max=str(s["max"]))
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")          # pretty print (python 3.9+)
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def to_html(filtered, stats):
    rows = ""
    for r in filtered:
        rows += (f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                 f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>\n")
    branch_rows = ""
    for b, s in stats["by_branch"].items():
        branch_rows += (f"<tr><td>{b}</td><td>{s['count']}</td><td>{s['mean']}</td>"
                        f"<td>{s['min']:.0f}</td><td>{s['max']:.0f}</td></tr>\n")

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
    body {{ font-family: Arial, sans-serif; margin: 30px; background: #f7f7f7; }}
    h2 {{ color: #1f4e79; }}
    table {{ border-collapse: collapse; margin-bottom: 25px; background: white; }}
    th, td {{ border: 1px solid #bbb; padding: 8px 14px; text-align: left; }}
    th {{ background: #1f4e79; color: white; }}
    tr:nth-child(even) {{ background: #eaf1f8; }}
    .info {{ color: #555; font-size: 14px; }}
</style>
</head>
<body>
<h2>Students with Score &ge; {THRESHOLD}</h2>
<p class="info">Generated on {datetime.now().strftime('%d-%m-%Y %H:%M')} |
{len(filtered)} of {stats['total_records']} students |
Overall mean {stats['mean_score']}, min {stats['min_score']:.0f}, max {stats['max_score']:.0f}</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table>
<h2>Branch-wise Summary (all students)</h2>
<table>
<tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>
{branch_rows}</table>
<p class="info">Divyansh Sahariya (RU-25-10485)</p>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    if not os.path.exists(CSV_FILE):
        create_csv()

    records = read_csv()
    stats = summary(records)

    print("\n----- Summary statistics -----")
    print(f"Records : {stats['total_records']}")
    print(f"Mean    : {stats['mean_score']}")
    print(f"Min/Max : {stats['min_score']} / {stats['max_score']}")
    print(f"\n{'Branch':<8}{'Count':>6}{'Mean':>8}{'Min':>6}{'Max':>6}")
    for b, s in stats["by_branch"].items():
        print(f"{b:<8}{s['count']:>6}{s['mean']:>8}{s['min']:>6.0f}{s['max']:>6.0f}")

    # cleaned + filtered records (only active students above threshold)
    filtered = [r for r in records if r["Score"] >= THRESHOLD and r["Status"] == "Active"]
    filtered.sort(key=lambda r: r["Score"], reverse=True)
    print(f"\n{len(filtered)} active students have score >= {THRESHOLD}:")
    for r in filtered:
        print(f"   {r['ID']:>2}  {r['Name']:<15}{r['Branch']:<5}{r['Score']:.0f}")

    to_json(filtered, stats)
    to_xml(filtered, stats)
    to_html(filtered, stats)
    print("\nExported ->", ", ".join(os.path.basename(p) for p in (JSON_FILE, XML_FILE, HTML_FILE)))


if __name__ == "__main__":
    main()
