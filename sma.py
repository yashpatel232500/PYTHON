import pandas as pd

def calculate_sma(df, length=9):
    """
    Calculate Simple Moving Average (SMA)

    Parameters:
        df : Pandas DataFrame
        length : SMA Period

    Returns:
        DataFrame with SMA column
    """

    df["Close"] = df["Close"].astype(float)

    df["SMA"] = df["Close"].rolling(window=length).mean()

    return df