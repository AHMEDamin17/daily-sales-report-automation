📊 Daily Sales Report Automation

This project is a Python automation tool that connects to a MySQL database, generates a daily sales report in Excel, and emails it automatically using the Gmail API.

The goal is to save time for businesses by eliminating the manual process of preparing and sending daily sales summaries.

✨ Features

Fetches sales data from MySQL database (using XAMPP for local testing).

Generates a well-formatted Excel report with totals.

Sends the report as an email attachment via Gmail API.

Stores reports inside a reports/ folder for easy tracking.

🛠️ Tech Stack

Python → pandas, mysql-connector, google-api-python-client

MySQL → XAMPP local database

Gmail API → Secure email sending with OAuth2

📂 Project Structure
resume-builder-app/
│── email_report.py     # Main automation script
│── requirements.txt    # Python dependencies
│── sales.sql           # Sample database + data
│── reports/            # Auto-generated Excel reports
│── credentials.json    # Gmail API credentials
│── token.json          # OAuth2 token (auto-created)

⚙️ Setup

Clone the repository

git clone https://github.com/your-username/daily-sales-report-automation.git
cd daily-sales-report-automation


Install dependencies

pip install -r requirements.txt


Import sales.sql into MySQL database.

Add your credentials.json (Gmail API).

Run the script

python email_report.py

The script automatically:

Fetches today’s sales.

Creates daily_report_YYYY-MM-DD.xlsx.

Sends it to the configured email.

🤝 About

This is a beginner-friendly automation project created to showcase skills in Python, MySQL, and APIs. Open for contributions, improvements, and freelance collaboration.
contact:aminkhizer377@gmail.com 
