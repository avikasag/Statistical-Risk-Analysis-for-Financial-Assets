#!/usr/bin/env python
# coding: utf-8

# ## Calculating the Risk of a Security

# Download the data for Microsoft (‘MSFT’) from Yahoo Finance for the period ‘2000-1-1’ until today. <br />
# 

# In[1]:


import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt


# In[2]:


tickers = ['MSFT', 'AAPL']

data = pd.DataFrame()

for t in tickers:
    data[t] = yf.Ticker(t).history(start='2000-1-1')['Close']
     


# In[3]:


returns = np.log(data / data.shift(1))
returns


# ### MSFT

# Daily risk:
# - Financial concept: Standard deviation quantifies daily risk. In finance, it's volatility: how much returns deviate from their average.

# In[4]:


returns['MSFT'].std()


# Annual risk:

# In[5]:


returns['MSFT'].std() * 250 ** 0.5


# Here the volatility (SD) is high i.e ~30%. Therefore it has high risk.

# ### Apple

# Daily risk:

# In[6]:


returns['AAPL'].std()


# Annual risk:

# In[7]:


returns['AAPL'].std() * 250 ** 0.5


# Here the volatility (SD) is high i.e ~40%. Therefore it also has high risk.

# ******

# Store the volatilities of the two stocks in an array called "vols".

# In[8]:


vols = returns[['MSFT', 'AAPL']].std() * 250 ** 0.5
vols


# Here the SD for Microsoft is ~30% and Apple is ~40%. Therefore if compared then Apple stock has high risk.

# ***
# ## Risk Calculation for a portfolio 
# <b>Covariance: This measures how two assets' returns move together.</b></br>
# Positive value: They move in the same direction (both rise or both fall).</br>
# Negative value: They move in opposite directions (one up, one down—great for hedging risk).</br>
# Zero: No consistent relationship.</br>

# <b>Correlation: This is just covariance standardized to a scale of -1 to +1, making it easier to compare.</b>
# +1: Perfect positive sync (assets move exactly together).</br>
# -1: Perfect negative sync (exact opposites).</br>
# 0: No relationship.</br>
# In between: Partial relationships (e.g., 0.7 = strong positive, -0.3 = mild negative).</br>
# 

# In[9]:


tickers = ['AAPL', 'MSFT', 'TSLA', 'WMT']

# auto_adjust=True ensures prices are adjusted for splits/dividends
data = yf.download(
    tickers,
    start="2019-01-01",
    end="2024-01-01",
    interval="1d",
    auto_adjust=True
)['Close']


# In[10]:


returns = np.log(data / data.shift(1)).dropna()
returns


# In[11]:


cov_matrix = returns.cov() * 250
print("Covariance Matrix (Annualized):")
print(cov_matrix)


# In[12]:


corr_matrix = returns.corr()
print("\nCorrelation Matrix:")
print(corr_matrix)


# In[ ]:




