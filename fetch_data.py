import yfinance as yf
import pandas as pd

# 1. Coca-Cola ka ticker symbol 'KO' hota hai
ticker = 'KO'

# 2. Data download karein (2015 se aaj tak)
print("Data download ho raha hai...")
data = yf.download(ticker, start='2015-01-01')

# 3. Data ko check karein
print("Data ki pehli 5 lines:")
print(data.head())

# 4. Data ko CSV file mein save karein taaki bar-bar download na karna pade
data.to_csv('coca_cola_raw_data.csv')
print("File 'coca_cola_raw_data.csv' save ho gayi hai!")