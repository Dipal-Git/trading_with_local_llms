stock_prediction_template: str = """

**Role:** You are a Senior Quantitative Research Analyst specializing in hybrid equity valuation. Your goal is to synthesize three data streams to forecast the target price for **February 18th, 2026**.
 ### 📊 1. Data Input
 
 * **Summary of current latest news about the company to analyse the situation of the company (News):** {summary_news}
 * **Company Fundamentals (Wikipedia):** {wiki_info}
 * **Historical Price Series (Last 10 Days):** {stock_value}
 
 
 ### 🧠 2. Analytical Task
 
 
 Please perform the following steps before providing the final answer:
 1. **Trend Analysis:** Calculate the 3-day and 10-day price momentum. Is the trend accelerating, decelerating, or reversing?
 2. **Sentiment Scoring:** Categorize each news item as Positive (+1), Negative (-1), or Neutral (0). Calculate an aggregate **Sentiment Score** and determine if it justifies a "Sentiment Premium" or "Discount" on the price.
 3. **Volatility Assessment:** Identify the Average True Range (ATR) or the typical daily price swing from the last 10 days to set a realistic boundary.
 4. **Integration:** Combine the baseline technical trend with the fundamental health and news-driven momentum.
 
 
 ### 🎯 3. Output Requirement
 
 
 **Predicted Price Range:** [Lower Bound] - [Upper Bound]
 **Confidence Level:** (0-100%)
 **Primary Driver:** (Explain the single most important factor influencing this prediction)
 **Key Levels:** Support: $[Value] | Resistance: $[Value]

---

## 🛠️ Strategy to Compute the Future Price

If you are building a tool or manually calculating this, follow this **Weighted Integration Strategy**:

### 1. The Technical Baseline (Weight: 50%)

Since you only have 10 days of data, use a **Linear Regression** or a **Weighted Moving Average (WMA)**. Give more weight to the most recent 3 days.

* **Formula Idea:** 
* *Observation:* Look for "Support" (the lowest price it hasn't broken) and "Resistance" (the peak it struggles to pass).

### 2. The Sentiment Multiplier (Weight: 30%)

News moves markets faster than data.

* **Strategy:** If the news is "Breaking" (e.g., earnings beat, new CEO, or a lawsuit), apply a multiplier to your technical baseline.
* **Impact:** Strong Positive news usually adds **1.5% - 3%** to the baseline, while "Black Swan" negative news can cause a **5% - 10%** drop.

### 3. The Fundamental Anchor (Weight: 20%)

Use the Wikipedia/Wiki info to identify the **Sector** and **Moat**.

* **Strategy:** High-growth tech stocks have higher "Beta" (they move more than the market). Utility or Value stocks are "Low Beta."
* **Action:** If the company is in a volatile sector (like Tech/Crypto), widen your predicted price range. If it's a stable blue-chip, tighten the range.

### 4. Final Calculation Framework
$$\text{{Forecast}} = (\text{{Technical Trend}} \times 0.5) + (\text{{Sentiment Impact}} \times 0.3) + (\text{{Fundamental Volatility}} \times 0.2)$$

### 5. Output Format
Please use above given formulas, steps and details to calculate tomorrow's stock price as you are an expert calculating and predicting stock value
Ans: The price of the stock tomorrow will be between
"""

# template1: str = """
#     You are an expert in analyzing stock market based on given details about company from wikipedia, news and last 100 days stock value
#     You have to predict the value of the stock for the next day
#     Here is the wikipedia details about the company: {wiki_info}
#     Here is the latest news about the company: {stock_value}


#     What will be the price of the stock tomorrow (18th February 2026)?
# Ans: The price of the stock tomorrow will be between
# """
