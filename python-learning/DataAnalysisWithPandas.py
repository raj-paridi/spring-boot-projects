import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. NumPy: Generate numerical data
days = np.arange(1, 8)
sales = np.array([120, 150, 130, 170, 210, 250, 230])

# 2. Pandas: Organize into a table and calculate a rolling average
df = pd.DataFrame({'Day': days, 'Sales': sales})
df['3_Day_Avg'] = df['Sales'].rolling(window=3).mean()
print(df)

# 3. Matplotlib: Plot the results
plt.plot(df['Day'], df['Sales'], marker='o', label='Daily Sales')
plt.plot(df['Day'], df['3_Day_Avg'], linestyle='--', label='3-Day Average')

plt.title('Weekly Sales Trend')
plt.xlabel('Day of Week')
plt.ylabel('Revenue ($)y of Wee')
plt.legend()
plt.show()