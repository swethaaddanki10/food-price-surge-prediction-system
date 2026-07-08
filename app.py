import streamlit as st
import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
import plotly.express as px

st.set_page_config(
    page_title="Food Price Forecasting",
    page_icon="🌾",
    layout="wide"
)


st.title("🌾 Food Price Forecasting using ARIMA")

st.markdown("""
Predict future agricultural commodity prices,
detect price surges and receive smart buying recommendations.
""")


@st.cache_data
def load_data():
    df = pd.read_csv("south_india_commodities_2020_2025.csv")
    df["Arrival_Date"] = pd.to_datetime(df["Arrival_Date"])
    return df

df = load_data()
def predict_price(state, district, market, commodity, period):

    try:

        filtered = df[
            (df['State'] == state) &
            (df['District'] == district) &
            (df['Market'] == market) &
            (df['Commodity'] == commodity)
        ].copy()

        if len(filtered) < 30:
            return {"error": "Not enough historical data for prediction."}

        filtered = filtered.sort_values("Arrival_Date")

        data = filtered[['Arrival_Date','Modal_Price']]
        data = data.set_index("Arrival_Date")

        # Train ARIMA
        model = ARIMA(data, order=(5,1,0))
        model_fit = model.fit()

        # Forecast
        forecast = model_fit.forecast(steps=period)

        predicted_prices = forecast.values / 100

        future_dates = pd.date_range(
            start=pd.Timestamp.today() + pd.Timedelta(days=1),
            periods=period,
            freq="D"
        ).strftime("%Y-%m-%d")

        current_price = data["Modal_Price"].iloc[-1] / 100
        future_price = predicted_prices[-1]

        surge_percent = ((future_price-current_price)/current_price)*100
        
        if surge_percent > 15:
            trend="High Increase"
            recommendation="Buy Early"

        elif surge_percent>5:
            trend="Moderate Increase"
            recommendation="Buy Soon"

        elif surge_percent<-10:
            trend="Price Drop"
            recommendation="Wait to Buy"

        else:
            trend="Stable"
            recommendation="Safe to Buy"

        explanation=(
            f"The predicted current price of {commodity} in {market} is "
            f"₹{current_price:.2f}/kg. "
            f"The expected price after {period} days is "
            f"₹{future_price:.2f}/kg. "
            f"Trend: {trend} ({surge_percent:.2f}%)."
        )

        return{
            "current_price":round(current_price,2),
            "future_price":round(future_price,2),
            "surge_percent":round(surge_percent,2),
            "trend":trend,
            "recommendation":recommendation,
            "explanation":explanation,
            "future_dates": list(future_dates),
            "predicted_prices": [round(i,2) for i in predicted_prices],
        }

    except:
        return {"error":"Prediction failed."}
st.sidebar.header("Select Location")


states = sorted(df["State"].unique())

state = st.sidebar.selectbox(
    "State",
    states
)


districts = sorted(
    df[df["State"] == state]["District"].unique()
)

district = st.sidebar.selectbox(
    "District",
    districts
)


markets = sorted(
    df[
        (df["State"] == state) &
        (df["District"] == district)
    ]["Market"].unique()
)

market = st.sidebar.selectbox(
    "Market",
    markets
)

commodities = sorted(
    df[
        (df["State"] == state) &
        (df["District"] == district) &
        (df["Market"] == market)
    ]["Commodity"].unique()
)

commodity = st.sidebar.selectbox(
    "Commodity",
    commodities
)

period = st.sidebar.selectbox(
    "Forecast Period",
    [7,30]
)

predict = st.sidebar.button(
    "🔮 Predict Price",
    use_container_width=True
)

if predict:

    result = predict_price(
        state,
        district,
        market,
        commodity,
        period
    )

    if "error" in result:
        st.error(result["error"])

    else:

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "💰 Current Price",
                f"₹{result['current_price']}/kg"
            )

        with col2:
            st.metric(
                "📈 Future Price",
                f"₹{result['future_price']}/kg"
            )

        with col3:
            st.metric(
                "⚠ Surge %",
                f"{result['surge_percent']}%"
            )

        with col4:
            st.metric(
                "📊 Trend",
                result["trend"]
            )

        st.divider()

        if result["recommendation"] == "Buy Early":
            st.error("🚨 Recommendation: Buy Early")

        elif result["recommendation"] == "Buy Soon":
            st.warning("🟡 Recommendation: Buy Soon")

        elif result["recommendation"] == "Wait to Buy":
            st.info("🔵 Recommendation: Wait to Buy")

        else:
            st.success("🟢 Recommendation: Safe to Buy")

        st.subheader("Prediction Summary")

        st.write(result["explanation"])
        st.subheader("📅 Future Forecast")

        forecast_df = pd.DataFrame({
    "Date": result["future_dates"],
    "Predicted Price (₹/kg)": result["predicted_prices"]
})

        st.dataframe(
    forecast_df,
    use_container_width=True
)
        st.subheader("📈 Forecast Trend")

        chart_df = pd.DataFrame({
    "Date": result["future_dates"],
    "Price": result["predicted_prices"]
})

        fig = px.line(
    chart_df,
    x="Date",
    y="Price",
    markers=True,
    title="Predicted Price Trend"
)

        fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Price (₹/kg)",
    template="plotly_white"
)

        st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "displayModeBar": False
    }
)

st.divider()

st.caption(
    "Built with Streamlit, ARIMA, Pandas and Statsmodels"
)