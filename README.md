# 📈 AI-Powered Equity Analysis

This is an automated financial analysis tool that leverages **Llama 3.2** (via Ollama) and **LangChain** to perform hybrid stock valuation. It synthesizes technical historical data, fundamental company background, and real-time news sentiment to predict short-term stock price movements.

## ⚖️ Disclaimer

*This tool is for **educational and research purposes only**. Financial markets are inherently volatile. Never make investment decisions based solely on the output of an AI model.*

## 🚀 Features

* **Multi-Source Data Fusion**:
* **Market Data**: Fetches 10-day historical OHLC data via `yfinance`.
* **Fundamental Context**: Scrapes company profiles directly from Wikipedia.
* **Real-Time Sentiment**: Aggregates and summarizes the latest news using DuckDuckGo Search.


* **Local LLM Processing**: Uses `llama3.2` locally via Ollama—ensuring data privacy and no API costs.
* **Advanced Prompt Engineering**: Implements a weighted integration strategy:
* **50%** Technical Baseline
* **30%** Sentiment Multiplier
* **20%** Fundamental Anchor



## 🛠️ Tech Stack

* **LLM Framework**: LangChain, Ollama (`llama3.2`)
* **Data APIs**: `yfinance`, `wikipedia`, `duckduckgo_search` (DDGS)
* **Data Processing**: Pandas

## 📋 Prerequisites

Before running the project, ensure you have **Ollama** installed and the model pulled:

```bash
# Install Ollama (if not already)
# Then pull the required model
ollama pull llama3.2

```

## ⚙️ Installation

1. **Clone the repository**:
```bash
gh repo clone Dipal-Git/trading_with_local_llms
cd trading_with_local_llms

```


2. **Install dependencies**:
```bash
pip install langchain langchain-ollama yfinance wikipedia duckduckgo-search pandas

```



## 🖥️ Usage

Run the main entry point and follow the CLI prompts to enter the Company Name and Ticker Symbol:

```bash
python main.py

```

### **Workflow Example:**

1. Input: `Apple`, `AAPL`
2. The system fetches the last 10 days of trading data.
3. It scrapes the Wikipedia entry for Apple Inc.
4. It searches for the 5 most recent news articles and summarizes them.
5. **Llama 3.2** processes this context through a specialized Quantitative Analyst prompt to output a price prediction and confidence level.

## 📁 Project Structure

| File | Description |
| --- | --- |
| `main.py` | The central orchestration script and LangChain execution. |
| `yfinance_data.py` | Handles historical stock price retrieval. |
| `wiki.py` | Scrapes fundamental company data. |
| `ddgs_search_full_text.py` | Manages news searching and recursive summarization. |
| `stock_prediction_prompt.py` | Contains the complex "Senior Quant" logic and weighting formulas. |

## ⚖️ The Weighted Integration Strategy

To calculate the final forecast, the model uses a hybrid formula that mimics a professional quantitative analyst's workflow. It balances technical momentum with qualitative shifts.

### 1. The Mathematical Framework

The model calculates the predicted price using the following weighted distribution:

$$\text{Forecast} = (\text{Technical Trend} \times 0.5) + (\text{Sentiment Impact} \times 0.3) + (\text{Fundamental Volatility} \times 0.2)$$

### 2. Breakdown of Components

| Component | Weight | Data Source | Logic Applied |
| --- | --- | --- | --- |
| **Technical Baseline** | **50%** | `yfinance` | Uses a **Weighted Moving Average (WMA)**. It prioritizes the most recent 3 days of trading to identify if momentum is accelerating or hitting "Resistance." |
| **Sentiment Multiplier** | **30%** | `DuckDuckGo News` | Acts as a volatility trigger. Positive news (earnings beat) adds a **1.5%–3%** premium, while negative news (lawsuits) applies a **5%–10%** discount. |
| **Fundamental Anchor** | **20%** | `Wikipedia` | Determines the **Beta (Volatility)**. A "Tech" categorization widens the predicted range, while a "Utility" categorization tightens it for stability. |

### 3. Step-by-Step Execution Flow

1. **Trend Analysis**: The LLM looks at the 10-day historical table and determines the "slope" of the price.
2. **Sentiment Scoring**: Each news summary is categorized as **+1 (Positive)**, **0 (Neutral)**, or **-1 (Negative)**.
3. **Volatility Assessment**: The model identifies the **Average True Range (ATR)**—the typical daily swing—to ensure the predicted "Lower" and "Upper" bounds are realistic.
4. **Final Integration**: The weights are applied to the baseline price to output the specific forecast for the target date.
