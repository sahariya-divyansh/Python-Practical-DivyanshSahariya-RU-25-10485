# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

STOP_WORDS = {"the", "a", "an", "to", "of", "in", "on", "for", "from", "is", "at", "and", "with", "by"}

MESSAGES = {
    "INFO": [
        "User login successful for user admin",
        "Server started on port 8080",
        "Database connection established",
        "Request served for /api/products",
        "Cache refreshed successfully",
        "Scheduled backup completed",
        "User logout for user admin",
    ],
    "WARNING": [
        "High memory usage detected on server",
        "Response time slow for /api/orders",
        "Disk usage above 80 percent",
        "Retrying database connection",
    ],
    "ERROR": [
        "Database connection timeout",
        "Failed to load config file",
        "Payment service returned 500 error",
        "User login failed for user guest",
    ],
}


def generate_log(lines=25):
    """Write a sample log file (mode 'w' creates / overwrites)."""
    random.seed(7)
    t = datetime(2026, 12, 15, 9, 0, 0)
    levels = ["INFO"] * 6 + ["WARNING"] * 2 + ["ERROR"] * 2   # mostly INFO like a real server
    with open(LOG_FILE, "w") as f:
        for _ in range(lines):
            t += timedelta(seconds=random.randint(5, 300))
            level = random.choice(levels)
            msg = random.choice(MESSAGES[level])
            f.write(f"{t.strftime('%Y-%m-%d %H:%M:%S')} [{level}] {msg}\n")
    print(f"Sample log written -> {os.path.basename(LOG_FILE)} ({lines} lines)")


def analyse_log():
    total_lines = total_words = total_chars = 0
    level_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_freq = {}
    error_lines = []

    with open(LOG_FILE, "r") as f:            # read mode, file object iterated line by line
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())

            for level in level_count:
                if f"[{level}]" in line:
                    level_count[level] += 1
                    if level == "ERROR":
                        error_lines.append(line.strip())

            # only count words in the message part (after the "]")
            message = line.split("]", 1)[1]
            for w in message.lower().split():
                w = w.strip(".,:/")
                if w.isalpha() and w not in STOP_WORDS:
                    word_freq[w] = word_freq.get(w, 0) + 1

    top5 = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
    return total_lines, total_words, total_chars, level_count, top5, error_lines


def write_report(lines, words, chars, levels, top5, errors):
    with open(REPORT_FILE, "w") as r:
        r.write("=" * 50 + "\n")
        r.write("          SERVER LOG ANALYSIS REPORT\n")
        r.write("=" * 50 + "\n")
        r.write(f"Log file      : {os.path.basename(LOG_FILE)}\n")
        r.write(f"Generated on  : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")
        r.write(f"Total lines      : {lines}\n")
        r.write(f"Total words      : {words}\n")
        r.write(f"Total characters : {chars}\n\n")
        r.write("Severity levels:\n")
        for level, c in levels.items():
            r.write(f"  {level:<8}: {c:>3}  ({c / lines * 100:5.1f}%)  {'#' * c}\n")
        r.write("\nTop 5 most frequent words:\n")
        for i, (w, c) in enumerate(top5, 1):
            r.write(f"  {i}. {w:<12} {c}\n")
        r.write("\nError entries:\n")
        for e in errors:
            r.write(f"  - {e}\n")
        r.write("=" * 50 + "\n")


def append_audit(status):
    with open(AUDIT_FILE, "a") as a:          # append mode keeps old entries
        a.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | log_analyzer run | {status}\n")


def main():
    if not os.path.exists(LOG_FILE):
        generate_log()
    else:
        ans = input("server.log already exists. Regenerate it? (y/n): ").strip().lower()
        if ans == "y":
            generate_log()

    try:
        result = analyse_log()
        write_report(*result)
        append_audit("SUCCESS")
    except (FileNotFoundError, IndexError) as e:
        append_audit(f"FAILED - {e}")
        print("Something went wrong:", e)
        return

    # show the report on screen too
    with open(REPORT_FILE, "r") as r:
        print(r.read())
    print("Report saved to report.txt, run logged in audit.txt")


if __name__ == "__main__":
    main()
