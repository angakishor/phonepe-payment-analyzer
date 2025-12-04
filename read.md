# 📱 PhonePe Payment Analyzer  
A complete end-to-end **Streamlit web application** that analyzes PhonePe PDF statements and generates financial insights such as **total spending, total received amount, category-wise expenses, top merchants, and spending trends**.

This project helps users understand **where their money is going**, identify spending patterns, and track financial habits easily.

---

## 🚀 Live Demo  
🔗 *Coming soon after Render deployment*

---

## ✨ Features

### ✅ **PDF Upload**
Upload your PhonePe monthly statement in PDF format.

### ✅ **Automatic Transaction Extraction**
The app reads the PDF and extracts:
- Date  
- Merchant  
- Transaction Type (DEBIT / CREDIT)  
- Amount  

### ✅ **Smart Categorization**
Each transaction is automatically categorized:
- Food & Snacks  
- Groceries & Shopping  
- Fuel  
- Travel (APSRTC, bus tickets)  
- Mobile Recharge  
- Education  
- Income  
- Others  

### ✅ **Summary Metrics**
- 💸 **Total Money Spent**  
- 💰 **Total Money Received**

### ✅ **Charts & Analytics**
- Category-wise spend (Bar Chart)  
- Daily spending trend (Line Chart)  
- Top merchants (Table)

### ✅ **Download Cleaned Data**
Download processed CSV for further analysis.

---

## 🛠 Tech Stack

| Component | Technology |
|----------|------------|
| Frontend | Streamlit |
| Backend | Python |
| PDF Parsing | pdfplumber |
| Data Processing | pandas |
| Visualization | matplotlib / Streamlit charts |
| Deployment | Render.com |

---

## 📂 Project Structure

