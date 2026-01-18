# Statistical-Risk-Analysis-for-Financial-Assets
This project focuses on quantifying market risk for individual securities and diversified portfolios by leveraging adjusted historical price data. Through log return modeling and covariance–correlation analysis, it examines asset dependency and diversification benefits, forming the statistical foundation for portfolio risk assessment and capital allocation in financial institutions.

The analysis leverages **historical stock price data** to compute:

* Log returns
* Covariance and correlation matrices
* Portfolio-level risk insights

The project is intentionally designed to reflect **real-world financial risk workflows**, rather than purely academic modeling.

---

## 🎯 Motivation (Why This Project?)

Financial firms care less about just coding and more about **how well you understand risk behavior in markets**.

This project was built to:

* Demonstrate **risk intuition** (volatility, co-movement, diversification)
* Show **clean financial data handling**
* Apply **industry-standard assumptions** (adjusted prices, annualization, trading days)
* Bridge the gap between **quantitative analysis and business interpretation**

---

## 📊 Data Source

* **Yahoo Finance (`yfinance`)**
* Daily adjusted closing prices
* Time period: **2019–2024**

Assets analyzed:

* Apple (AAPL)
* Microsoft (MSFT)
* Tesla (TSLA)
* Walmart (WMT)

---

## 🧮 Methodology

### 1️⃣ Return Calculation

* Daily **log returns** are computed:

  `ln(P_t / P_{t-1})`

* Log returns are preferred because they:

  * Handle compounding naturally
  * Are additive over time
  * Are standard in quantitative finance

### 2️⃣ Risk Measurement

* **Covariance Matrix (Annualized)**

  * Measures how assets move together
  * Annualized using **250 trading days**

* **Correlation Matrix**

  * Standardized measure of dependency
  * Useful for diversification analysis

---

## 📈 Key Financial Concepts Demonstrated

* Market risk & volatility
* Asset co-movement
* Diversification benefits
* Portfolio risk foundation
* Time-series return analysis

This forms the **base layer** for advanced topics such as:

* Portfolio optimization (Markowitz)
* Value at Risk (VaR)
* Expected Shortfall
* Beta and CAPM modeling

---

## 🛠️ Tech Stack

* **Python**
* `pandas`, `numpy`
* `yfinance`
* Jupyter Notebook

---

## 🧠 Who This Project Is For

* Financial institutions
* Risk & portfolio analytics teams
* Quantitative & data analyst roles
* Asset management & investment research teams

