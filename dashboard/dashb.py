import pandas as pd
import sqlite3
import seaborn as sns 
import matplotlib.pyplot as plt

# Connect to database
conn = sqlite3.connect('db/database.db')

# Load summary table
summary = pd.read_sql('SELECT * FROM summary', conn)

# Plot
summary.plot(kind='bar', x='Product_Category', y='Quantity_Sold')
plt.figure(figsize=(8,5))
sns.barplot(x='Product_Category', y='avg_price', data=summary, palette='viridis')
plt.title('Average Price per Product Category')
plt.ylabel('Average Price')
plt.show()

plt.show()

# Close connection
conn.close()
