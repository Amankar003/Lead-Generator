import pandas as pd
from scraper import scrape_data
import os
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Table
import zipfile
from google import genai
from dotenv import load_dotenv

# Load env
load_dotenv()

# ✅ NEW CLIENT (IMPORTANT)
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def process_leads(link):
    data = scrape_data(link)

    if not data:
        return None

    df = pd.DataFrame(data)

    df.drop_duplicates(inplace=True)
    df.fillna("N/A", inplace=True)

    df["Has Website"] = df["Website"].apply(
        lambda x: "No" if x == "N/A" else "Yes"
    )

    return df


def generate_emails(df):
    emails = []

    for _, row in df.iterrows():
        prompt = f"""
Write a short personalized cold email (under 120 words).

Business Name: {row['Name']}
Has Website: {row['Has Website']}

Offer website development and AI automation services.
Make it human, friendly and not robotic.
"""

        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

            emails.append(response.text)

        except Exception as e:
            print(e)
            emails.append("Error generating email")

    df["Email"] = emails
    return df


def export_files(df):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    os.makedirs("output", exist_ok=True)

    csv_path = f"output/leads_{timestamp}.csv"
    pdf_path = f"output/leads_{timestamp}.pdf"
    zip_path = f"output/leads_{timestamp}.zip"

    # CSV
    df.to_csv(csv_path, index=False)

    # PDF
    pdf = SimpleDocTemplate(pdf_path)
    table_data = [df.columns.tolist()] + df.values.tolist()
    table = Table(table_data)
    pdf.build([table])

    # ZIP
    with zipfile.ZipFile(zip_path, 'w') as z:
        z.write(csv_path)
        z.write(pdf_path)

    return zip_path