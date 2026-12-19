# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import re

FOLDER = Path(__file__).resolve().parent
LOG = FOLDER / "server.log"
REPORT = FOLDER / "report.txt"
AUDIT = FOLDER / "audit.txt"


def generate_sample_log():
    events = [
        ("INFO", "Server started"), ("INFO", "Database connected"),
        ("WARNING", "Memory usage high"), ("INFO", "Request completed"),
        ("ERROR", "Database timeout"), ("INFO", "Cache refreshed"),
        ("WARNING", "Disk space low"), ("INFO", "User logged in"),
        ("ERROR", "Request failed"), ("INFO", "Request completed"),
        ("INFO", "Backup started"), ("WARNING", "Slow request detected"),
        ("INFO", "Backup completed"), ("ERROR", "Connection lost"),
        ("INFO", "Database connected"), ("WARNING", "Memory usage high"),
        ("INFO", "Request completed"), ("ERROR", "File not found"),
        ("INFO", "Health check passed"), ("INFO", "Cache refreshed"),
        ("WARNING", "Disk space low"), ("INFO", "Server running"),
    ]
    start = datetime(2026, 12, 1, 9, 0)
    with LOG.open("w", encoding="utf-8") as file:
        for i, (level, message) in enumerate(events):
            timestamp = start + timedelta(minutes=i)
            file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")


def analyze_log():
    with LOG.open("r", encoding="utf-8") as file:
        content = file.read()
    lines = content.splitlines()
    counts = Counter()
    messages = Counter()
    for line in lines:
        parts = line.split(maxsplit=3)
        if len(parts) == 4 and parts[2] in ("INFO", "WARNING", "ERROR"):
            counts[parts[2]] += 1
            messages.update(re.findall(r"\b[a-z]+\b", parts[3].lower()))
    words = content.split()
    report = [
        "SERVER LOG ANALYSIS",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words (whitespace separated): {len(words)}",
        f"Total characters (including newlines): {len(content)}",
        "",
        "Severity counts:",
    ]
    for severity in ("INFO", "WARNING", "ERROR"):
        report.append(f"{severity}: {counts[severity]}")
    report.append("\nTop 5 words in complete log (excluding numeric timestamps):")
    all_words = Counter(re.findall(r"\b[a-z]+\b", content.lower()))
    for word, frequency in all_words.most_common(5):
        report.append(f"{word}: {frequency}")
    report.append("\nTop 5 words in log messages:")
    for word, frequency in messages.most_common(5):
        report.append(f"{word}: {frequency}")
    result = "\n".join(report) + "\n"
    with REPORT.open("w", encoding="utf-8") as file:
        file.write(result)
    with AUDIT.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} | Log analysis completed\n")
    print(result)
    print("Files saved in:", FOLDER)


if __name__ == "__main__":
    if not LOG.exists():
        generate_sample_log()
    analyze_log()
