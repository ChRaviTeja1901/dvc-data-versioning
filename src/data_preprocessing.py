import numpy as np
import pandas as pd
import os

def load_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print(f"Data loaded successfully from {file_path}")
        return data
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def preprocess_data(data):
    data = data.select_dtypes(exclude=['object'])  # Keep only numerical columns

    data = data[data['Length of Membership'] > 1]  # Filter rows
    data.drop(columns=['Avg. Session Length'], inplace=True)
    return data

def save_data(data, file_path=None):
    try:
        if not file_path:
            file_path = os.path.join("data", "preprocessed", "data_preprocessed_only_numerical.csv")
        
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        data.to_csv(file_path, index=False)
        print(f"Data saved successfully to {file_path}")
    
    except Exception as e:
        print(f"Error saving data to {file_path}: {e}")

def main():
    file_path = os.path.join("data", "raw", "data.csv")
    data = load_data(file_path)

    data = preprocess_data(data)
    save_data(data)

if __name__ == "__main__":
    main()