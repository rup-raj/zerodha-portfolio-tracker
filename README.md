# Zerodha Portfolio Tracker 📊

A Python-based automation project that connects to the **Zerodha Kite API**, fetches your **current holdings**, and export it in Excel portfolio tracker with **live prices**.

---

## 🚀 Features
- Automatically generates and refreshes access tokens daily.
- Securely stores credentials using `.env` (no hardcoded secrets).
- Export in the Excel file.
- Logs all activities for transparency.
- Ready for automation via Task Scheduler or Cron Job.

---

## 🧠 Tech Stack
- **Language:** Python 3.9+
- **APIs:** Zerodha Kite Connect
- **Libraries:** `pandas`, `openpyxl`, `python-dotenv`, `kiteconnect`
- **Storage:** Excel (.xlsx)
- **Environment:** Local System

---

## ⚙️ Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/zerodha-portfolio-tracker.git
   cd zerodha-portfolio-tracker

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   
3. **Add credentials**
   ```bash
   API_KEY=your_api_key_here
   API_SECRET=your_api_secret_here
   REDIRECT_URL=https://your-redirect-url

   
4. **Run the script**
   ```bash
   python main.py
   