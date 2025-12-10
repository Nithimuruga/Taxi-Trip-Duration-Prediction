#!/usr/bin/env python3
"""
Test script to verify the fixed model implementation
"""

import os
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

def test_fixed_model_creation():
    """Test that the fixed model is created properly"""
    model_folder = 'models'
    model_path = os.path.join(model_folder, 'fixed_taxi_trip_model.pkl')
    
    # Check if model file exists
    if os.path.exists(model_path):
        print("✓ Fixed model file exists")
        
        # Try to load the model
        try:
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
            print("✓ Fixed model loads successfully")
            
            # Test prediction
            distance = 10.0
            time_encoded = 1  # Afternoon
            features = np.array([[distance, time_encoded]])
            prediction = model.predict(features)
            print(f"✓ Model prediction works: {prediction[0]:.2f} minutes for 10km afternoon trip")
            return True
        except Exception as e:
            print(f"✗ Error loading model: {e}")
            return False
    else:
        print("✗ Fixed model file does not exist")
        return False

def test_options_dataset():
    """Test that options dataset functionality works"""
    uploads_folder = 'uploads'
    options_path_file = os.path.join(uploads_folder, 'options_dataset_path.txt')
    
    if os.path.exists(options_path_file):
        print("✓ Options dataset path file exists")
        
        # Read the path
        with open(options_path_file, 'r') as f:
            options_data_path = f.read().strip()
        
        if os.path.exists(options_data_path):
            print("✓ Options dataset file exists")
            
            # Try to load the dataset
            try:
                df = pd.read_csv(options_data_path)
                print(f"✓ Options dataset loads successfully with {len(df)} rows")
                return True
            except Exception as e:
                print(f"✗ Error loading options dataset: {e}")
                return False
        else:
            print("✗ Options dataset file not found at specified path")
            return False
    else:
        print("⚠ Options dataset path file does not exist (expected if no dataset uploaded yet)")
        return True  # This is OK if no dataset has been uploaded yet

if __name__ == "__main__":
    print("Testing fixed model implementation...")
    print("=" * 50)
    
    model_test = test_fixed_model_creation()
    print()
    options_test = test_options_dataset()
    
    print()
    print("=" * 50)
    if model_test and options_test:
        print("✓ All tests passed! The fixed model implementation is working correctly.")
    else:
        print("✗ Some tests failed. Please check the implementation.")