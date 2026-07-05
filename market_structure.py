# market_structure.py


def detect_bos(df):

    df["Bullish_BOS"] = False
    df["Bearish_BOS"] = False

    last_swing_high = None
    last_swing_low = None

    broken_high = False
    broken_low = False


    for i in range(len(df)):

        # Store latest swing high
        if df.loc[i, "Swing_High"]:

            last_swing_high = float(df.loc[i, "High"])
            broken_high = False


        # Store latest swing low
        if df.loc[i, "Swing_Low"]:

            last_swing_low = float(df.loc[i, "Low"])
            broken_low = False



        close = float(df.loc[i, "Close"])



        # =====================
        # Bullish BOS
        # =====================

        if (
            last_swing_high is not None
            and close > last_swing_high
            and broken_high == False
        ):

            df.loc[i, "Bullish_BOS"] = True

            broken_high = True



        # =====================
        # Bearish BOS
        # =====================

        if (
            last_swing_low is not None
            and close < last_swing_low
            and broken_low == False
        ):

            df.loc[i, "Bearish_BOS"] = True

            broken_low = True



    return df





def detect_choch(df):

    df["Bullish_CHoCH"] = False
    df["Bearish_CHoCH"] = False


    last_high = None
    last_low = None


    trend = None



    for i in range(len(df)):


        # Update swing levels

        if df.loc[i, "Swing_High"]:

            last_high = float(df.loc[i, "High"])



        if df.loc[i, "Swing_Low"]:

            last_low = float(df.loc[i, "Low"])




        close = float(df.loc[i, "Close"])




        # =====================
        # Bullish Trend
        # =====================

        if trend == "bullish":


            # Break previous low
            if last_low is not None and close < last_low:


                df.loc[i, "Bearish_CHoCH"] = True

                trend = "bearish"




        # =====================
        # Bearish Trend
        # =====================

        elif trend == "bearish":


            # Break previous high

            if last_high is not None and close > last_high:


                df.loc[i, "Bullish_CHoCH"] = True

                trend = "bullish"





        # =====================
        # First Trend Detection
        # =====================


        if trend is None:


            if last_high is not None and close > last_high:

                trend = "bullish"



            elif last_low is not None and close < last_low:

                trend = "bearish"




    return df