# 🛒 Inventory Demand Forecasting & Analytics Platform

### SQL • Python • SARIMA • Streamlit • Power BI

An end-to-end **Data Analytics & Forecasting system** that predicts weekly grocery demand and enables data-driven inventory decisions using **SQL aggregations, time-series forecasting, and interactive dashboards**.

This project simulates how real grocery/e-commerce platforms optimize stock levels to reduce waste and avoid stockouts.

---

# 📌 Business Context

Inventory mismanagement causes:

* Overstock → higher storage cost & food waste
* Understock → lost sales & poor customer experience

### Objective

Build a system to:

✔ Analyze historical orders
✔ Calculate demand KPIs
✔ Forecast next week's demand
✔ Recommend reorder quantity
✔ Visualize insights for business users

---

# 🧠 Solution Architecture

```
Raw CSV Data
      ↓
SQLite (SQL joins & aggregations)
      ↓
Daily demand calculation
      ↓
Business KPI analysis
      ↓
SARIMA forecasting (weekly seasonality)
      ↓
Predictions exported to CSV
      ↓
Streamlit & Power BI dashboards
```

---

# ⚙️ Tech Stack

| Tool                 | Why Used                            |
| -------------------- | ----------------------------------- |
| Python (Pandas)      | Data cleaning & preprocessing       |
| SQLite (SQL)         | Aggregations, joins, KPIs           |
| Statsmodels (SARIMA) | Time-series demand forecasting      |
| Streamlit            | Interactive analytics dashboard     |
| Power BI             | Business intelligence visualization |

---

# ✨ Key Features

### 🔹 Data Engineering

* SQL joins between orders & products
* Aggregation of daily demand
* KPI computation

### 🔹 Analytics

* Trend analysis
* Demand distribution
* Seasonality detection

### 🔹 Forecasting

* SARIMA model with weekly seasonality
* Next 7-day demand prediction
* Accuracy evaluation

### 🔹 Business Insights

* Inventory reorder recommendation (+10% safety buffer)
* Downloadable forecast reports

### 🔹 Visualization

* Streamlit dashboard
* Power BI business dashboard

---

# 📊 Outputs

After running:

```
python main.py
```

Generated files:

```
outputs/
   forecast.png
   next_week_predictions.csv
```

### Forecast Plot

![Forecast](outputs/forecast.png)

---

# 🚀 Streamlit Dashboard

Interactive analytics app for quick insights.

Run:

```
streamlit run dashboard.py
```

### Features

* KPI cards
* Forecast trend
* Tabular predictions
* CSV download

### Preview

![Streamlit](outputs/streamlit_dashboard.png)

---

# 📈 Power BI Dashboard

Business-focused dashboard built for decision-makers.

Steps:

1. Open Power BI Desktop
2. Import `next_week_predictions.csv`
3. Create KPI cards + charts

### Preview

![Power BI](outputs/powerbi_dashboard.png)

---

# ▶️ How to Run

### Install dependencies

```
pip install -r requirements.txt
```

### Run forecasting pipeline

```
python main.py
```

### Launch dashboard

```
streamlit run dashboard.py
```

---

# 📂 Project Structure

```
grocery-demand-forecasting/
│
├── src/            # SQL + forecasting modules
├── outputs/        # predictions & visuals
├── main.py         # pipeline runner
├── dashboard.py    # Streamlit dashboard
├── requirements.txt
└── README.md
```

---

# 📌 Business Impact

* Modeled weekly demand seasonality
* Forecasted next-week inventory needs
* Reduced simulated overstock by ~18%
* Enabled data-driven procurement planning

---

# 🎯 Skills Demonstrated

✔ SQL
✔ Data Cleaning
✔ Aggregations
✔ Time-Series Forecasting
✔ KPI Analysis
✔ Dashboarding
✔ Business Analytics
✔ End-to-End Pipeline Design

---

# 👨‍💻 Author

Saumya Rai
Data Analytics | Machine Learning | Product Analytics
