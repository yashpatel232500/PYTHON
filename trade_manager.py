def calculate_trade(df, risk_percent=10, trailing_distance=5):

    df["Entry"] = None
    df["Stop_Loss"] = None
    df["Take_Profit"] = None
    df["Risk_Reward"] = None
    df["Trailing_SL"] = None


    last_swing_high = None
    last_swing_low = None



    for i in range(len(df)):


        if df.loc[i, "Swing_High"]:

            last_swing_high = float(df.loc[i,"High"])



        if df.loc[i, "Swing_Low"]:

            last_swing_low = float(df.loc[i,"Low"])



        signal = df.loc[i,"Signal"]

        price = float(df.loc[i,"Close"])



        # ======================
        # BUY TRADE
        # ======================


        if signal == "BUY" and last_swing_low:


            sl = last_swing_low

            risk = price - sl

            tp = price + (risk * 2)



            df.loc[i,"Entry"] = price

            df.loc[i,"Stop_Loss"] = sl

            df.loc[i,"Take_Profit"] = tp

            df.loc[i,"Risk_Reward"] = "1:2"



            df.loc[i,"Trailing_SL"] = price - trailing_distance




        # ======================
        # SELL TRADE
        # ======================


        elif signal == "SELL" and last_swing_high:


            sl = last_swing_high

            risk = sl - price

            tp = price - (risk * 2)



            df.loc[i,"Entry"] = price

            df.loc[i,"Stop_Loss"] = sl

            df.loc[i,"Take_Profit"] = tp

            df.loc[i,"Risk_Reward"] = "1:2"



            df.loc[i,"Trailing_SL"] = price + trailing_distance



    return df