import pickle
import sys
import os

path = r"c:\Users\Pranav\OneDrive\Desktop\Documents\HAM10000\cnn_label_encoder.pkl"

try:
    with open(path, 'rb') as f:
        le = pickle.load(f)
        print(f"Classes: {le.classes_}")
        print(f"Number of classes: {len(le.classes_)}")
except Exception as e:
    print(f"Error loading pickle: {e}")
