import matplotlib.pyplot as plt
def sales_trend(df):
    daily_sales = df.groupby('date')['sales'].sum()
    plt.figure()
    daily_sales.plot()
    plt.title("Daily Sales Trend")
    plt.savefig("outputs/sales_trends.png")
