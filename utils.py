def process_data(df):
    df['Daily Return']= (df['Close']-df['Open'])/df['Open']
    df['MA_7']= df['Close'].rolling(window=7).mean()
    high_52= df['Close'].max()
    low_52= df['Close'].min()
    return df, high_52, low_52

def volatility(df):
    return df['Close'].std()
