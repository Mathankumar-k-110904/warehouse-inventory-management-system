# Warehouse Inventory Management System

## Overview

This project is a Python-based Warehouse Inventory Management System
that reads inventory data from a CSV file, identifies low-stock items,
calculates reorder quantities, assigns priority levels, exports a
restock report, and generates a simulated email alert.

## Features

-   Read inventory data from `stock.csv`
-   Detect low-stock products
-   Calculate reorder quantity
-   Assign **Low** and **Critical** priority levels
-   Export `restock_report.csv`
-   Generate a warehouse email alert

## Technologies Used

-   Python
-   CSV Module

## Project Structure

``` text
Warehouse_Project/
│── warehouse.py
│── stock.csv
│── restock_report.csv
```

## How to Run

1.  Open the project folder.
2.  Run:

``` bash
python warehouse.py
```

3.  The program generates:
    -   `restock_report.csv`
    -   Warehouse email alert in the terminal.

## Author

**Mathan Kumar K**
