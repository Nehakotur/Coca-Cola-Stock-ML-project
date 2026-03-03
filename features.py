import pandas as pd
import matplotlib.pyplot as plt

# 1. Data load karein
df = pd.read_csv('coca_cola_raw_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

# 2. Moving Averages nikalna (Feature Engineering)
# SMA 20: Pichle 20 dinon ka average
df['SMA_20'] = df['Close'].rolling(window=20).mean()

# SMA 50: Pichle 50 dinon ka average
df['SMA_50'] = df['Close'].rolling(window=50).mean()

# 3. Naye features ke saath data ko save karna
df.to_csv('coca_cola_features.csv', index=False)
print("Naye features ke saath file 'coca_cola_features.csv' save ho gayi hai!")

# 4. Graph par dekhein ki Average kaise dikhta hai
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'], label='Actual Price', color='red', alpha=0.5)
plt.plot(df['Date'], df['SMA_20'], label='20 Day Average', color='blue')
plt.plot(df['Date'], df['SMA_50'], label='50 Day Average', color='green')

plt.title('Coca Cola Price with Moving Averages')
plt.legend()
plt.show()