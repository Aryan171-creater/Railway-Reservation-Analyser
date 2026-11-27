# Railway Reservation Analyzer (PS No. 84)

A Python console application built using **Pandas** and **Matplotlib** to analyze railway booking records, validate fare data, compute train-wise bookings and confirmed revenue, and visualize results using bar charts.

---

## Features
- **Data Validation & Cleaning:** Automatically skips rows with missing or non-numeric fares with clear console warnings without crashing.
- **Error Handling:** Gracefully handles missing CSV files (`FileNotFoundError`).
- **Bookings Analysis:** Groups reservations by train, displays booking counts, and generates a bar chart.
- **Revenue Analysis:** Filters `Confirmed` tickets only, calculates revenue per train and total confirmed revenue, and plots a bar chart.
- **Status Grouping:** Summarizes `Confirmed`, `Waiting`, and `Cancelled` ticket counts.

---

## Prerequisites & Installation

Ensure you have **Python 3** installed along with `pandas` and `matplotlib`:

```bash
pip install pandas matplotlib
```

---

## Project Structure

```text
├── railway_analyzer.py   # Main single-file Python solution
├── bookings.csv          # Sample dataset (5 columns, 10 rows)
└── README.md             # Project documentation
```

---

## How to Run

1. Place `railway_analyzer.py` and `bookings.csv` in the same directory.
2. Run the script from your terminal/console:
   ```bash
   python railway_analyzer.py
   ```
3. Press **Enter** when prompted for the filename to load `bookings.csv` (or type a custom filename such as `missing.csv` to test error handling).
4. Choose an option from the interactive menu:
   - `1`: Bookings per train
   - `2`: Revenue per train (Confirmed only)
   - `3`: Ticket status summary
   - `4`: Exit

---

## Test Cases Covered

| Test Case | Scenario | Input | Expected Output |
| :--- | :--- | :--- | :--- |
| **Test Case 1** | Normal Input | `bookings.csv` (10 valid rows) -> Option `1` | `Gondwana : 4`, `Rajdhani : 3`, `Shatabdi : 3`, `Total bookings: 10` + Bar chart |
| **Test Case 2** | Boundary / Minimum Input | Single row (`1001,Shatabdi,CC,950,Confirmed`) -> Option `2` | `Shatabdi : Rs. 950`, `Total confirmed revenue: Rs. 950` + 1-bar chart |
| **Test Case 3 (a)** | Invalid Input (Missing File) | `missing.csv` | `Error: File 'missing.csv' not found.` |
| **Test Case 3 (b)** | Invalid Input (Corrupt Fare) | Extra row `1011,Gondwana,SL,abc,Confirmed` | `Warning: Row with PNR 1011 skipped - invalid fare.` & `Valid records analysed: 10` |
| **Test Case 4** | Different Valid Scenario | `bookings.csv` -> Option `2` | `Rajdhani : Rs. 4100`, `Gondwana : Rs. 2540`, `Shatabdi : Rs. 1900`, `Total confirmed revenue: Rs. 8540` |