# 🌾 Food Price and Surge Prediction System

An interactive machine learning application that forecasts agricultural commodity prices using the **ARIMA time-series forecasting model**. The system predicts future prices, detects potential price surges, analyzes trends, and provides smart buying recommendations through an interactive dashboard.

---

## 📌 Features

- 📈 Agricultural commodity price forecasting
- 🌾 Dynamic filtering by State, District, Market, and Commodity
- 📅 Forecasts for the next 7 or 30 days
- ⚠️ Price surge detection
- 📊 Trend analysis (Increase, Stable, Price Drop)
- 💡 Smart buying recommendations
- 📉 Interactive forecast visualization
- 🖥️ User-friendly Streamlit dashboard

---

## 🛠️ Tech Stack

- Python
- ARIMA (Statsmodels)
- Pandas
- NumPy
- Streamlit
- Plotly

---

## 📂 Dataset

The project uses historical agricultural market price data containing:

- State
- District
- Market
- Commodity
- Arrival Date
- Minimum Price
- Maximum Price
- Modal Price

The model uses historical modal prices to forecast future commodity prices.

---

## ⚙️ How It Works

1. Select a State.
2. Select a District.
3. Select a Market.
4. Select a Commodity.
5. Choose a forecast period (7 or 30 days).
6. Click **Predict Price**.
7. The system:
   - Trains an ARIMA model using historical data.
   - Predicts future prices.
   - Calculates price surge percentage.
   - Identifies the market trend.
   - Generates a smart buying recommendation.
   - Displays an interactive forecast chart.

---

## 📊 Output

The dashboard displays:

- Current Price (₹/kg)
- Forecasted Price (₹/kg)
- Surge Percentage
- Market Trend
- Buying Recommendation
- Prediction Summary
- Future Price Table
- Interactive Forecast Chart

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Move into the project folder

```bash
cd YOUR_REPOSITORY
```

Run the application

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
Food-Price-and-Surge-Prediction-System/
│
├── app.py
├── south_india_commodities_2020_2025.csv
├── requirements.txt
├── README.md
```

---

## 📈 Model Evaluation

The ARIMA model was evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE)

The model was tested across multiple commodity-market combinations to evaluate forecasting performance.

---

## 🎯 Future Enhancements

- Weather data integration
- Inflation analysis
- Government policy impact
- Market demand forecasting
- Real-time API integration
- Deployment on Streamlit Cloud

---

## 👨‍💻 Author

**Addanki Sai Sri Swetha**

- GitHub: https://github.com/swethaaddanki10
