from extract import extract_data
from transform import transform_data
from load import load_data

def run_pipeline():
    data = extract_data()
    clean_data, summary = transform_data(data)
    load_data(clean_data, summary)

if __name__ == "__main__":
    run_pipeline()
