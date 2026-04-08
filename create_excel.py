import pandas as pd
import os

def generate_excel():
    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    
    # Products to test
    items = [
        {"product": "iphone"},
        {"product": "samsung"},
        {"product": "camera"}, # Intentionally missing to test FAIL case
        {"product": "laptop"},
        {"product": "headphones"},
        {"product": "watch"},
        {"product": "tablet"},
        {"product": "drone"},  # Intentionally missing to test FAIL case
        {"product": "monitor"},
        {"product": "keyboard"}
    ]
    
    df = pd.DataFrame(items)
    file_path = os.path.join(data_dir, "products.xlsx")
    df.to_excel(file_path, index=False)
    print(f"Created {file_path}")

if __name__ == "__main__":
    generate_excel()
