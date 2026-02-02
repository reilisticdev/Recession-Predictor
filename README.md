# 📉 US Recession Predictor: Yield Curve Analysis

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Data Source](https://img.shields.io/badge/Data-Federal_Reserve_(FRED)-red)
![Focus](https://img.shields.io/badge/Focus-Macroeconomics-green)

## 📖 Overview
This project is an automated financial dashboard that monitors the **US Treasury Yield Curve** (specifically the spread between 10-Year and 2-Year notes). In Quantitative Finance, an "inverted yield curve" (where short-term rates exceed long-term rates) is historically the most reliable predictor of an upcoming economic recession.

This tool connects directly to the **Federal Reserve Economic Data (FRED)** API to fetch 25+ years of daily data, visualizes the spread, and correlates inversions with actual NBER-declared recession periods.

## 🚀 Key Features
* **Live Data Pipeline:** Automates data extraction from the FRED API (Federal Reserve Bank of St. Louis).
* **Macro-Economic Logic:** implementation of the standard "10Y-2Y Spread" recession indicator.
* **Historical Backtesting:** Visualizes how yield curve inversions have successfully predicted every major recession since 2000 (Dotcom Bubble, 2008 Financial Crisis, COVID-19).
* **Data Visualization:** Custom Matplotlib dashboard highlighting "Inversion Zones" (Danger signals).

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas (Time-series manipulation), Matplotlib (Visualization), Pandas-Datareader (API connection).
* **Data Source:** FRED API (Series: `T10Y2Y`, `USREC`).

## 📊 How to Run
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/recession-predictor.git](https://github.com/YOUR_USERNAME/recession-predictor.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Add your API Key:**
    * Get a free API key from [FRED](https://fred.stlouisfed.org/docs/api/api_key.html).
    * Open `recession_bot.py` and paste your key into the `API_KEY` variable.
4.  **Run the bot:**
    ```bash
    python recession_bot.py
    ```

## 📈 Results
The output dashboard visualizes the **Spread Percentage** over time.
* **Blue Line:** The difference between 10Y and 2Y yields.
* **Red Line (0%):** The "Inversion Threshold." When the blue line drops below this, a recession is signaled.
* **Grey Bars:** Actual recession periods declared by the NBER.

---
*Created by Reilyn Kevin Naidoo - IT & Data Science Student*