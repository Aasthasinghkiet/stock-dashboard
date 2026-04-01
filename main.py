from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils import process_data, volatility
import yfinance as yf
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

COMPANIES = ["INFY.NS", "TCS.NS", "RELIANCE.NS"]

@app.get("/")
def home():
    return {"message": "Stock API Running"}

@app.get("/companies")
def get_companies():
    return COMPANIES

@app.get("/data/{symbol}")
def get_data(symbol: str):
    df = yf.download(symbol, period="1y")

    # 🔥 FIX 1: flatten columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)

    df, _, _ = process_data(df)

    df = df.fillna(0)
    df['Date'] = df['Date'].astype(str)

    return df.tail(30).to_dict(orient="records")
@app.get("/summary/{symbol}")
def summary(symbol: str):
    df = yf.download(symbol, period="1y")
    df.reset_index(inplace=True)

    df, high, low = process_data(df)

    return {
        "52_week_high": high,
        "52_week_low": low,
        "avg_close": df['Close'].mean(),
        "volatility": volatility(df)
    }

@app.get("/compare")
def compare(symbol1: str, symbol2: str):
    df1 = yf.download(symbol1, period="1y")
    df2 = yf.download(symbol2, period="1y")

    return {
        symbol1: df1['Close'].pct_change().mean(),
        symbol2: df2['Close'].pct_change().mean()
    }