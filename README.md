# 📊 Stock Data Intelligence Dashboard

## 🚀 Overview

This project is a mini financial data platform that fetches real-time stock market data, processes it using Python, and visualizes insights through REST APIs and a simple dashboard.

It demonstrates skills in data handling, API development, and frontend visualization.

---

## 🧩 Features

* 📈 Fetch real-time stock data using yfinance
* 🧮 Calculate:

  * Daily Return
  * 7-day Moving Average
  * 52-week High & Low
  * Volatility (custom feature)
* ⚡ REST APIs built using FastAPI
* 📊 Interactive Dashboard using Chart.js
* 🔄 Compare two stocks (bonus feature)

---

## 🔗 API Endpoints

### 1. Get Companies

```bash
GET /companies
```

Returns list of available stocks

---

### 2. Get Stock Data

```bash
GET /data/{symbol}
```

Returns last 30 days stock data

---

### 3. Get Summary

```bash
GET /summary/{symbol}
```

Returns:

* 52-week High
* 52-week Low
* Average Close Price
* Volatility

---

### 4. Compare Stocks (Bonus)

```bash
GET /compare?symbol1=INFY.NS&symbol2=TCS.NS
```

---

## ⚙️ Tech Stack

* Python
* FastAPI
* Pandas
* yfinance
* Chart.js (for visualization)

---

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run backend server

```bash
uvicorn main:app --reload
```

### 3. Open API Docs

```
http://127.0.0.1:8000/docs
```

### 4. Run Dashboard

Open `index.html` in your browser

---

## 📸 Dashboard Preview

*(Add screenshot here)*

---

## 💡 Extra Features

* Volatility calculation for stock analysis
* Interactive chart visualization
* Clean API structure with real-time data

---

## 📌 Conclusion

This project demonstrates the ability to work with financial datasets, build scalable APIs, and create simple yet effective visual dashboards.

---

## 🙌 Author

Aastha Singh
