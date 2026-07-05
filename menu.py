def choose_symbol():

    symbols = {
        "1": "BTCUSDT",
        "2": "ETHUSDT",
        "3": "SOLUSDT",
        "4": "BNBUSDT",
        "5": "XRPUSDT"
    }

    print("\nChoose Trading Pair\n")

    for key, value in symbols.items():
        print(f"{key}. {value}")

    choice = input("\nEnter choice: ")

    return symbols.get(choice, "BTCUSDT")


def choose_timeframe():

    timeframes = {
        "1": "1m",
        "2": "3m",
        "3": "5m",
        "4": "15m",
        "5": "30m",
        "6": "1h",
        "7": "4h",
        "8": "1d"
    }

    print("\nChoose Timeframe\n")

    for key, value in timeframes.items():
        print(f"{key}. {value}")

    choice = input("\nEnter choice: ")

    return timeframes.get(choice, "15m")