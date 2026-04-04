import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to database
conn = sqlite3.connect('db/database.db')

# Load summary table
summary = pd.read_sql('SELECT * FROM summary', conn)

# Plot
summary.plot(kind='bar', x='Product_Category', y='total_price')

plt.show()

# Close connection
conn.close()
