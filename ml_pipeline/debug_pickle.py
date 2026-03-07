import pickle
import os
import sys

path = r"c:\Users\Pranav\OneDrive\Desktop\Documents\HAM10000\cnn_label_encoder.pkl"

print(f"Testing pickle load for: {path}")

try:
    with open(path, 'rb') as f:
        data = pickle.load(f)
    print("Success with default load!")
    print(data)
except Exception as e:
    print(f"Default load failed: {e}")

try:
    print("Trying encoding='latin1'...")
    with open(path, 'rb') as f:
        data = pickle.load(f, encoding='latin1')
    print("Success with latin1!")
    print(data)
except Exception as e:
    print(f"latin1 load failed: {e}")

try:
    print("Trying encoding='bytes'...")
    with open(path, 'rb') as f:
        data = pickle.load(f, encoding='bytes')
    print("Success with bytes!")
    print(data)
except Exception as e:
    print(f"bytes load failed: {e}")
