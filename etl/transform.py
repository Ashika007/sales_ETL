import pandas as pd

def transform_data(df):
    # Remove nulls
    df = df.dropna()

    # Convert date
    df['Sale_Date'] = pd.to_datetime(df['Sale_Date'])

    # Create new columns
    df['total_price'] = df['Quantity_Sold'] * df['Unit_Price']

    # Aggregate
    summary = df.groupby('Product_Category').agg({
        'Quantity_Sold': 'sum',
        'total_price': 'sum'
    }).reset_index()
    
    summary['avg_price'] = summary['total_price'] / summary['Quantity_Sold']

    return df, summary