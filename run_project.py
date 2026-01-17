from src.data_loader import load_data
from src.eda import sales_trend
from src.forecasting import forecast_sales

df = load_data("data/sales_data.csv")

sales_trend(df)

forecast = forecast_sales(df)
print("30-Day Sales Forecast:")
print(forecast)
