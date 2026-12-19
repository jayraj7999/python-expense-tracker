<img width="1080" height="1350" alt="image" src="https://github.com/user-attachments/assets/d4e1c865-3762-4e29-aa7d-394d52b1d7ca" />
<img width="1080" height="1350" alt="image" src="https://github.com/user-attachments/assets/313cf161-5ced-4337-ac3f-72b18793f31a" />
<img width="1080" height="1350" alt="image" src="https://github.com/user-attachments/assets/d67333dd-0774-4f7e-abff-bf80c798f591" />
# Personal Expense Tracker

A Python-based command-line application for managing personal income and expenses.

## Features

- Add income transactions
- Add expense transactions
- View transaction history
- Delete transactions
- Calculate total income and expenses
- Calculate current balance
- Category-wise expense analysis
- Monthly financial reports
- Expense visualization using bar charts
- Income vs Expense visualization using pie charts
- SQLite database for persistent storage

## Technologies Used

- Python
- SQLite
- Pandas
- Matplotlib

## Project Structure

python-expense-tracker/
├── main.py
├── database.py
├── reports.py
├── requirements.txt
└── README.md

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Open the project directory:

cd python-expense-tracker

Install dependencies:

pip install -r requirements.txt

Run the application:

python main.py

## How It Works

The application provides a menu-based command-line interface.

Users can add income and expense transactions with an amount,
category, description, and date.

All transaction information is stored in an SQLite database.

Pandas is used to process transaction data and generate financial
reports, while Matplotlib is used for data visualization.

## Future Improvements

- Graphical user interface
- User authentication
- Budget management
- Export reports to CSV/PDF
- Advanced financial analytics

## Author

Jayraj
