📧 AI Customer Support Email Triage & Analytics Logger

A Python-based automation pipeline that ingests customer emails, classifies them into actionable business categories (Support, Sales, Billing), assigns priority levels (High, Medium, Low), and generates a structured CSV report for analytics.

🚀 Key Features

• Automated Text Classification: Categorizes incoming messages based on intent and keywords (Support, Sales, Billing).
• Urgency Scoring: Flags high-priority issues (High, Medium, Low) for immediate support escalation.
• Structured Reporting: Exports clean tabular logs (triaged_emails_report.csv) ready for dashboarding in Excel or Tableau.

🛠️ Tech Stack

• Language: Python 3
• Libraries: pandas

📂 Repository Contents

• email_triage.py: Main Python script containing the classification and urgency detection logic.
• triaged_emails_report.csv: Generated output report showing categorized customer emails.

▶️ How to Run

1. Install the required dependency:bash
pip install pandas
Use code with caution.
2. Run the script:bash
python email_triage.py
Use code with caution.
