import sqlite3

def load_data(df, summary):
    conn = sqlite3.connect('db/database.db')

    df.to_sql('sales', conn, if_exists='replace', index=False)
    summary.to_sql('summary', conn, if_exists='replace', index=False)

    conn.close()