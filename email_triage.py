import pandas as pd

# Sample incoming customer emails data
emails_data = [
    {"id": 101, "sender": "ali@example.com", "subject": "App crashing on login", "body": "My account is locked and the app keeps crashing urgently."},
    {"id": 102, "sender": "sara@example.com", "subject": "Pricing for enterprise plan", "body": "We want to buy 50 licenses for our sales team."},
    {"id": 103, "sender": "ahmed@example.com", "subject": "Invoice discrepancy", "body": "I was charged twice on my last billing statement."},
    {"id": 104, "sender": "zain@example.com", "subject": "Feature inquiry", "body": "Does your platform integrate with Google Sheets?"},
    {"id": 105, "sender": "hina@example.com", "subject": "System error 500", "body": "Critical bug in dashboard export, need immediate help."}
]

def classify_email(text):
    text = text.lower()
    if any(word in text for word in ["crash", "error", "bug", "locked", "help"]):
        return "Support"
    elif any(word in text for word in ["pricing", "buy", "licenses", "feature", "integrate"]):
        return "Sales"
    elif any(word in text for word in ["invoice", "charged", "billing", "payment"]):
        return "Billing"
    return "General"

def detect_urgency(text):
    text = text.lower()
    if any(word in text for word in ["urgently", "critical", "immediate", "locked", "twice"]):
        return "High"
    elif any(word in text for word in ["pricing", "buy", "feature"]):
        return "Medium"
    return "Low"

def process_emails(data):
    df = pd.DataFrame(data)
    df["full_text"] = df["subject"] + " " + df["body"]
    
    # Classify category and urgency
    df["Category"] = df["full_text"].apply(classify_email)
    df["Urgency"] = df["full_text"].apply(detect_urgency)
    
    # Drop helper column and save to CSV
    output_df = df[["id", "sender", "subject", "Category", "Urgency"]]
    output_df.to_csv("triaged_emails_report.csv", index=False)
    
    print("--- Email Triage Summary ---")
    print(output_df["Category"].value_counts())
    print("\nReport saved to 'triaged_emails_report.csv'!")

if __name__ == "__main__":
    process_emails(emails_data)
