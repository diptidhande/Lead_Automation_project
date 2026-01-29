import pandas as pd
import requests
import json
from datetime import datetime

INPUT_FILE = "data/leads.xlsx"
OUTPUT_FILE = "data/cleaned_leads.xlsx"
REPORT_FILE = "reports/summary_report.json"


def clean_data():
    df = pd.read_excel(INPUT_FILE)
    total_leads = len(df)

    # Remove extra spaces
    df = df.apply(
    lambda col: col.str.strip() if col.dtype == "object" else col
    )


    # Remove rows with missing email
    df = df[df["Email"].notna()]

    # Remove duplicate emails
    df_clean = df.drop_duplicates(subset="Email")
    duplicates_removed = total_leads - len(df_clean)

    df_clean.to_excel(OUTPUT_FILE, index=False)
    return df_clean, total_leads, duplicates_removed


def send_to_crm(lead):
    try:
        # Convert Timestamp to string
        for key, value in lead.items():
            if isinstance(value, pd.Timestamp):
                lead[key] = value.strftime("%Y-%m-%d")

        # Simulate CRM success
        with open("logs/crm_success.log", "a") as f:
            f.write(json.dumps(lead) + "\n")

        print("CRM status: SUCCESS (mock)")
        return True

    except Exception as e:
        print("CRM error:", e)
        return False




def send_welcome_email(email, name):
    print(f"Welcome email sent to {name} ({email})")


def generate_report(total, duplicates, success, failed):
    report = {
        "date": datetime.now().isoformat(),
        "total_leads": total,
        "duplicates_removed": duplicates,
        "successful_crm_updates": success,
        "failed_records": failed
    }

    with open(REPORT_FILE, "w") as f:
        json.dump(report, f, indent=4)


if __name__ == "__main__":
    df, total, duplicates = clean_data()

    success = 0
    failed = 0

    for _, row in df.iterrows():
        lead = row.to_dict()

        if send_to_crm(lead):
            send_welcome_email(lead["Email"], lead["Name"])
            success += 1
        else:
            failed += 1

    generate_report(total, duplicates, success, failed)

