# 🚀 Lead Generator (Google Maps Scraper)

A simple and powerful tool to **extract, filter, and analyze business leads** from Google Maps.

---

## 📌 Overview

This project helps you:

- Extract business data from Google Maps
- Organize leads into structured format
- Filter leads based on website availability
- View and download leads easily

⚠️ **Note:** This tool does NOT send emails. It is focused only on **lead extraction and filtering**.

---

## ⚡ Features

- 🔍 **Google Maps Scraping**
  - Extract:
    - Business Name  
    - Rating  
    - Address (optional)  
    - Website (if available)  
    - Phone (if available)

- 📊 **Lead Filtering**
  - Separate leads into:
    - ✅ With Website  
    - ❌ Without Website (high-value prospects)

- 🖥️ **Interactive UI**
  - Built using Streamlit
  - Clean table view of leads

- 📥 **Download Option**
  - Export leads in CSV format

---

## 🏗️ Project Structure
Lead-Generator/
│── app.py # Streamlit UI
│── scraper.py # Scraping logic (Playwright)
│── utils.py # Helper functions
│── requirements.txt
│── .env
│── .gitignore


---

## 🛠️ Tech Stack

- **Frontend:** Streamlit  
- **Backend:** Python  
- **Scraping:** Playwright  
- **Data Handling:** Pandas  

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Amankar003/Lead-Generator.git
cd Lead-Generator
```

2️⃣ Create Virtual Environment
python -m venv venv

Activate it:
Windows : venv\Scripts\activate
Mac/Linux : source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Application
streamlit run app.py


## 🧠 How It Works
Paste a Google Maps search URL
Scraper extracts business listings
Data is structured into a table
Leads are filtered into:
With Website
Without Website
You can view & download the data

