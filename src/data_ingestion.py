import pandas as pd
import numpy as np
import os

def load_data(url=None, file_path=None):
    try:
        if url:
            data = pd.read_csv(url)
            print(f"Data loaded successfully from {url}")
            return data
        elif file_path:
            data = pd.read_csv(file_path)
            print(f"Data loaded successfully from {file_path}")
            return data
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def save_data(data, file_path=None):
    try:
        if not file_path:
            file_path = os.path.join("data", "raw", "data.csv")
        
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        data.to_csv(file_path, index=False)
        print(f"Data saved successfully to {file_path}")
    except Exception as e:
        print(f"Error saving data to {file_path}: {e}")

def main():
    url = "https://raw.githubusercontent.com/araj2/customer-database/refs/heads/master/Ecommerce%20Customers.csv"
    data = load_data(url=url)
    
    if data is not None:
        save_data(data)


if __name__ == "__main__": 
    main()