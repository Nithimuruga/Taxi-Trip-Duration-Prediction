#!/usr/bin/env python3
"""
Demo script to demonstrate the PySpark Taxi Trip Duration Prediction System
"""

import os
import subprocess
import sys

def main():
    print("=== PySpark Taxi Trip Duration Prediction System Demo ===\n")
    
    # Check if required files exist
    if not os.path.exists("sample_training_data.csv"):
        print("Error: sample_training_data.csv not found!")
        return 1
        
    if not os.path.exists("sample_options_data.csv"):
        print("Error: sample_options_data.csv not found!")
        return 1
    
    print("1. Training the model with sample data...")
    model_path = "models/taxi_trip_model"
    
    # Train the model
    result = subprocess.run([
        sys.executable, "taxi_trip_training.py", 
        "sample_training_data.csv", model_path
    ], capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error training model: {result.stderr}")
        return 1
    
    print("   ✓ Model trained successfully!\n")
    
    print("2. Making a prediction with sample data...")
    
    # Make a prediction
    result = subprocess.run([
        sys.executable, "taxi_trip_prediction.py",
        model_path, "sample_options_data.csv",
        "Times Square", "Empire State Building", "Morning"
    ], capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error making prediction: {result.stderr}")
        return 1
    
    print("   Prediction results:")
    print(f"   {result.stdout}")
    
    print("3. System is ready for use!")
    print("   - Visit http://localhost:5000 in your browser")
    print("   - Upload your own datasets")
    print("   - Make predictions with the web interface")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())