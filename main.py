from menu import choose_symbol, choose_timeframe
from data_fetcher import get_candles
import pandas as pd
from indicators.sma import calculate_sma
from indicators.swing_points import find_swing_points
from indicators.market_structure import detect_bos, detect_choch
from indicators.signal_engine import generate_signal

from indicators.trade_manager import calculate_trade
print("=" * 40)
print("      Y-Trade Signal Engine")
print("=" * 40)


symbol = choose_symbol()
timeframe = choose_timeframe()


print("\nDownloading Market Data...\n")


df = get_candles(symbol, timeframe)


df = calculate_sma(df)

df = find_swing_points(df)

df = detect_bos(df)

df = detect_choch(df)

df = detect_choch(df)

df = generate_signal(df)

df = generate_signal(df)

df = calculate_trade(
    df,
    risk_percent=10,
    trailing_distance=5
)

print(
df[
[
"Close",
"Signal",
"Entry",
"Stop_Loss",
"Take_Profit",
"Risk_Reward",
"Trailing_SL"
]
].tail(20)
)