# Banking Management System (Python & MySQL)

A command-line Banking Management System built with **Python**, **MySQL**, and **Pandas**. Originally created in **Class 12 as a Computer Science project for the Board Exam external practical**, this project allows users to create bank accounts, search and view customer records, record deposits, and close accounts directly from the terminal.

## ✨ Features

* **Add Customer Account:** Store account number, name, age, occupation, address, mobile number, ID number, initial deposit, and account type (`Saving`, `RD`, `PPF`, `Current`).
* **Search & View Customers:** Look up accounts by Account Number, Name, Mobile Number, ID Number, or view all records in a formatted table using `pandas`.
* **Deposit Money:** Record monthly deposits linked to an account number.
* **Close Account:** Delete a customer's account and associated transaction records.
* **View Combined Account & Deposit Details:** Join account information with total deposited amounts.

## 🛠️ Built With

* **Python 3**
* **MySQL** (`mysql-connector-python`)
* **Pandas** – Formatted tabular output
* **python-dotenv** – Secure environment variable management

## 📝 Note

This project was originally developed in Class 12 for the Computer Science Board Exam (External Practical) to demonstrate Python–MySQL connectivity and database management.

## 📂 Project Structure

```text
Banking_management_system/
├── Banking_management.py   # Main Python application
├── requirements.txt        # Python dependencies
├── .env.example            # Template for environment variables
├── .gitignore              # Files excluded from Git tracking
└── README.md               # Project documentation


