import csv
import sys

# Try to import tabulate and handle if it's missing
try:
    from tabulate import tabulate
except ImportError:
    print("Error: The 'tabulate' module is not installed.")
    print("Install it by running: pip install tabulate")
    sys.exit(1)

# -----------------------------
# Instructions
# -----------------------------
USAGE = """
Usage: python pizza.py <csv_file>
Example: python pizza.py sicillian.csv
The CSV file should have a header row.
"""

# -----------------------------
# Check command-line arguments
# -----------------------------
if len(sys.argv) != 2:
    print("Error: Wrong number of command-line arguments.")
    print(USAGE)
    sys.exit(1)

filename = sys.argv[1]

if not filename.lower().endswith(".csv"):
    print("Error: Not a CSV file.")
    print(USAGE)
    sys.exit(1)

# -----------------------------
# Read and display CSV
# -----------------------------
try:
    with open(filename, 'r', newline='', encoding='utf-8') as file:
        tab = list(csv.reader(file))
except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")
    sys.exit(1)

# Pretty-print the table
table = tabulate(tab, headers='firstrow', tablefmt='grid')
print(table)
