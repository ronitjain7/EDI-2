import joblib
import os
import sys

path = r"c:\Users\Pranav\OneDrive\Desktop\Documents\HAM10000\cnn_label_encoder.pkl"

print(f"Testing joblib load for: {path}")

try:
    data = joblib.load(path)
    print("Success with joblib!")
    print(data)
    if hasattr(data, 'classes_'):
        print(f"Classes: {data.classes_}")
except Exception as e:
    print(f"joblib load failed: {e}")
