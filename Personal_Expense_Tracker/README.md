# 💰 Personal Expense Tracker

A simple, menu-driven **Personal Expense Tracker** built using Python. This project helps users record, manage, and analyse their daily expenses while keeping track of their monthly budget.

The application uses CSV and text files to store data, making it lightweight and easy to use without requiring a database.

## ✨ Features

- **Add Expenses:** Record expenses with a unique ID, date, category, description, and amount.
- **View Expenses:** Display all recorded transactions in a structured table.
- **Search Expenses:** Find expenses using their ID, category, or date.
- **Update Expenses:** Modify existing expense details.
- **Delete Expenses:** Remove unwanted expense records.
- **Expense Summary:** Calculate total, average, highest, and lowest expenses.
- **Category Analysis:** Understand how much money is spent in different categories.
- **Monthly Reports:** View monthly spending and expense summaries.
- **Budget Management:** Set a monthly budget and monitor spending.
- **Data Persistence:** Save expense records and budget information in local files.

## 🛠️ Technologies Used

- **Python 3** – Core programming language.
- **CSV Module** – Reading and writing expense records.
- **Datetime Module** – Handling and formatting dates.
- **OS Module** – Managing file paths and checking file existence.

## 📁 Project Structure

```text
Personal_Expense_Tracker/
│
├── main.py          # Main Python application
├── expenses.csv     # Stores expense records
├── budget.txt       # Stores monthly budget
└── README.md        # Project documentation
```

## ⚙️ Requirements

- Python 3.x installed on your computer.
- Visual Studio Code or any Python-compatible editor.

No external Python libraries are required.

## 🚀 How to Run the Project

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the project folder**

```bash
cd Personal_Expense_Tracker
```

**Step 3: Run the application**

```bash
python main.py
```

On some Windows systems, you can use:

```bash
py main.py
```

## 💾 Data Storage

The application uses two local files:

**1. expenses.csv**

Stores expense information in CSV format, including:
- Expense ID
- Date
- Category
- Description
- Amount

**2. budget.txt**

Stores the monthly budget amount entered by the user.

The application automatically reads and updates these files as users manage their expenses.

## 🎯 Project Objective

The objective of this project is to apply fundamental Python programming concepts to solve a real-world problem.

It demonstrates the use of:
- Functions and modular programming
- Lists and dictionaries
- Loops and conditional statements
- Exception handling
- File handling
- CSV data processing
- Date and time operations

## 🔮 Future Improvements

Some features that could be added in future versions:

- Graphical user interface (GUI)
- Data visualisation using charts
- Export monthly reports to PDF
- Password-based user authentication
- Custom date selection for expenses
- Database integration using SQLite

## 👩‍💻 Author

**Drishti Jhunjhunwala**

B.Tech – Computer Science and Engineering

VIT Chennai

---

⭐ If you find this project useful, consider giving the repository a star!
