
# FinTrack - Personal Expense Tracker and Financial Analytics

## 1. Project Overview

FinTrack is a Personal Expense Tracker and Financial Analytics application developed using Python and Streamlit.

It helps users record, manage, monitor and analyze their daily expenses. It provides financial summaries, category-wise analysis, budget monitoring and downloadable financial reports through an interactive dashboard.

## 2. Objectives

- Maintain personal expense records.
- Add, update and delete transactions.
- Analyze daily, weekly and monthly expenses.
- Monitor monthly income and budget.
- Identify highest and lowest transactions.
- Generate financial reports.
- Apply Data Structures and Algorithms to expense management.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- CSV
- ReportLab

## 4. Main Features

### Expense Management
- Add new expenses.
- Edit existing transactions.
- Delete transactions.
- Search transactions using Transaction ID.

### Financial Dashboard
- Total expenses.
- Average daily expenditure.
- Highest and lowest expenses.
- Budget monitoring.
- Category-wise spending charts.
- Daily expense trends.

### Data Structures
- Stack: Supports undo operations.
- Queue: Processes pending expenses using FIFO order.

### Algorithms
- Merge Sort: Sorts transactions by amount.
- Linear Search: Finds transactions using Transaction ID.

### Financial Analytics
- Daily, weekly and monthly expense analysis.
- Category-wise spending analysis.
- Monthly savings calculation.
- Budget versus actual spending.
- Overspending alerts.

### Reports
- Download expense records in CSV format.
- Generate PDF financial reports.
- Generate monthly financial reports.

## 5. Project Structure

FinTrack/
│
├── app.py
├── expense_manager.py
├── data_structures.py
├── algorithms.py
├── analytics.py
├── visualizations.py
├── settings_manager.py
├── report_generator.py
├── monthly_report.py
├── test_algorithms.py
├── requirements.txt
├── README.md
│
└── data/
    ├── expenses.csv
    └── settings.json

## 6. Installation

Install Python 3.13 or a compatible Python version.

Clone or download the project.

Open the project folder in VS Code.

Create a virtual environment:

python -m venv myenv

Activate it on Windows:

myenv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

## 7. Run the Application

Execute:

python -m streamlit run app.py

The application will open in your browser.

## 8. Run Tests

Execute:

python test_algorithms.py

## 9. Data Storage

Expense information is stored in a CSV file.

Financial settings such as monthly income and budget are stored in a JSON file.

## 10. Conclusion

FinTrack provides a simple and interactive way to manage personal finances.

It combines Python programming, Data Structures, Algorithms, data analysis and visualization to help users understand spending patterns and make better financial decisions.

## 11. Future Enhancements

- User authentication.
- Cloud database integration.
- Automatic recurring expense tracking.
- Advanced financial predictions.
- Mobile application support.
