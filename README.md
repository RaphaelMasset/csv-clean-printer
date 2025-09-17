# CSV Pretty Printer

## Short Description
A Python utility that reads a CSV file and displays it in a neatly formatted table using the tabulate library. Works with any CSV file containing a header row.

## Overview

Validates command-line arguments and file format.

Checks for missing CSV files and prints helpful error messages.

Uses tabulate to render CSV content in a clean, grid-style table.

Compatible with both Windows and macOS/Linux.

Provides clear usage instructions if run incorrectly.

## Prerequisites

Python 3.x

tabulate library (pip install tabulate)

## Usage

### Windows
```bash
python pizza.py <csv_file>
```

### macOS/Linux
```bash
python3 pizza.py <csv_file>
```

## Example Session
```bash
C:\projects\csv-printer> python pizza.py sicillian.csv
+-----------+-------------------+-------+
| Name | Ingredients | Size |
+===========+===================+=======+
| Margherita| Tomato, Mozzarella| Medium|
+-----------+-------------------+-------+
| Sicilian | Tomato, Mozzarella| Large |
+-----------+-------------------+-------+
Output displayed successfully!
```

## Notes

Ensure the CSV file has a header row.

The script prints a friendly usage message if run with wrong arguments or missing files.

Install tabulate before running: pip install tabulate.