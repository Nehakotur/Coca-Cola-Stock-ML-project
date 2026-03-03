import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import os

# 1. Data Load karein
file_name = 'coca_cola_raw_data.csv'
df = pd.read_csv(file_name, header=[0, 1], index_col=0)
df.columns = df.columns.get_level_values(0)
df = df.reset_index()

# 2. Features Tyar Karein (Machine ko kya dikhana hai)
df['MA20'] = df['Close'].rolling(window=20).mean()
df['MA50'] = df['Close'].rolling(window=50).mean()

# Missing values (NaN) ko hatayein
df = df.dropna()

# X = Input (Features), y = Output (Target)
X = df[['MA20', 'MA50']]
y = df['Close']

# 3. Data ko Train aur Test mein baantein
# 80% data machine ko seekhane ke liye, 20% test karne ke liye
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model Training
print("Machine seekh rahi hai (Model Training)...")
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

# 5. Accuracy Check Karein
predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)

print(f"Model Taiyar hai! Average Error: ${error:.2f}")

# 6. Future Prediction (Aaj ke data se kal ka price)
latest_data = X.tail(1)
future_price = model.predict(latest_data)
print(f"Coca-Cola ka agla predicted price: ${future_price[0]:.2f}")