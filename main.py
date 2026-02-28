from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

from wiki import Wikipedia
from yfinance_data import YahooFinance
from ddgs_search_full_text import SearchNews
from user_input import get_stock_name_and_ticker
from stock_prediction_prompt import stock_prediction_template
model = OllamaLLM(model = "llama3.2")


stock_name, ticker_name = get_stock_name_and_ticker()
wiki_info = Wikipedia.wikipedia_info(stock_name, ticker_name)[1]
stock_value = YahooFinance.stock_value_over_period(ticker_name, num_of_days = 10)
summary_news = SearchNews.get_final_summary_news(stock_name)

template: str = stock_prediction_template
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model
result = chain.invoke({"wiki_info":wiki_info, "stock_value":stock_value, "summary_news":summary_news})
print(result)
