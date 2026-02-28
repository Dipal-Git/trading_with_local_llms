import yfinance as yf
import pandas as pd
from ddgs import DDGS

class YahooFinance:
    @staticmethod
    def stock_value_over_period(ticker: str, num_of_days: int):
        stock = yf.Ticker(ticker)
        price = stock.history(period=f"{num_of_days}d")[:num_of_days]
        pd.set_option("display.max_rows", None, "display.max_columns", None)
        return price.iloc[0:num_of_days, 0:4]
