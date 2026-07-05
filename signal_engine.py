def generate_signal(df):

    df["Signal"] = "WAIT"

    last_structure = None
    previous_signal = "WAIT"


    for i in range(len(df)):

        close = float(df.loc[i, "Close"])
        sma = float(df.loc[i, "SMA"])


        if df.loc[i, "Bullish_CHoCH"]:
            last_structure = "bullish"


        elif df.loc[i, "Bearish_CHoCH"]:
            last_structure = "bearish"



        signal = "WAIT"



        if (
            last_structure == "bullish"
            and close > sma
        ):
            signal = "BUY"



        elif (
            last_structure == "bearish"
            and close < sma
        ):
            signal = "SELL"



        # only new signal

        if signal != previous_signal:

            df.loc[i, "Signal"] = signal

            previous_signal = signal



    return df