from statsmodels.tsa.holtwinters import ExponentialSmoothing
def forecast_sales(df):
    daily = df.groupby('date')['sales'].sum()
    model = ExponentialSmoothing(daily, trend='add')
    fit = model.fit()
    return fit.forecast(30)
