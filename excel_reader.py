import pandas as pd
import os

def get_products(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Excel file not found at: {file_path}")
    df = pd.read_excel(file_path)
    return df['product'].tolist()
