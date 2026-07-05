import pandas as pd

def find_swing_points(df, lookback=2):

    df["High"] = df["High"].astype(float)
    df["Low"] = df["Low"].astype(float)

    df["Swing_High"] = False
    df["Swing_Low"] = False

    for i in range(lookback, len(df)-lookback):

        current_high = df.loc[i, "High"]
        current_low = df.loc[i, "Low"]

        left_high = df["High"].iloc[i-lookback:i].max()
        right_high = df["High"].iloc[i+1:i+lookback+1].max()

        left_low = df["Low"].iloc[i-lookback:i].min()
        right_low = df["Low"].iloc[i+1:i+lookback+1].min()

        swing_high = current_high > left_high and current_high > right_high
        swing_low = current_low < left_low and current_low < right_low

        # Prevent one candle from being both
        if swing_high and not swing_low:
            df.loc[i, "Swing_High"] = True

        elif swing_low and not swing_high:
            df.loc[i, "Swing_Low"] = True

    return df