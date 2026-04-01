import yfinance as yf
import pandas as pd
df= yf.download("INFY.NS", period="1y")
df.reset_index(inplace=True)
print(df.head())
df.to_csv("infy_data.csv", index=False)
def get_stock_data(symbol):
    df= yf.download(symbol, period="1y")
    df.reset_index(inplace=True)
    return df
from utils import process_data
df, high, low= process_data(df)
print("52 Week High:", high)
print("52 Week Low:", low)
print(df.head())
