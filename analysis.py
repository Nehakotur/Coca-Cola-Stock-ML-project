import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. File load karein
file_name = 'coca_cola_raw_data.csv'

if os.path.exists(file_name):
    # Data read karna (PDF methodology ke hisab se)
    df = pd.read_csv(file_name, header=[0, 1], index_col=0)
    df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    df['Date'] = pd.to_datetime(df['Date'])

    # 2. Moving Averages (PDF Page 40-50 logic)
    # Ye machine learning ke liye features hain
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['MA50'] = df['Close'].rolling(window=50).mean()

    # 3. Plotting
    plt.figure(figsize=(12, 6))
    plt.plot(df['Date'], df['Close'], label='Actual Price', color='red', alpha=0.7)
    plt.plot(df['Date'], df['MA20'], label='20 Day Mean', color='blue')
    plt.plot(df['Date'], df['MA50'], label='50 Day Mean', color='green')

    plt.title('Coca-Cola Stock Analysis with Moving Averages')
    plt.legend()
    
    # Sabse important: Graph ko image ki tarah save karna
    plt.savefig('stock_graph.png') 
    print("Graph 'stock_graph.png' ke naam se save ho gaya hai. Folder mein dekhiye!")
    
    plt.show() 
else:
    print("Error: File nahi mili.")