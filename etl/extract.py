import pandas as pd

def extract_data():
    df = pd.read_csv('data/raw/sales_data.csv')
    return df