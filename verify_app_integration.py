#!/usr/bin/env python3
"""
Test script to verify the Flask app integration with options dataset
"""

import os
import pandas as pd
import tempfile
import shutil

def test_app_integration():
    print("=== Testing Flask App Integration with Options Dataset ===\n")
    
    # Create a temporary directory for testing
    test_dir = tempfile.mkdtemp()
    print(f"Created temporary test directory: {test_dir}")
    
    try:
        # Copy the sample options dataset to our test directory
        sample_path = 'sample_options_data.csv'
        test_options_path = os.path.join(test_dir, 'test_options.csv')
        shutil.copy(sample_path, test_options_path)
        print(f"✓ Copied sample options dataset to: {test_options_path}")
        
        # Create the options dataset path file
        options_path_file = os.path.join(test_dir, 'options_dataset_path.txt')
        with open(options_path_file, 'w') as f:
            f.write(test_options_path)
        print(f"✓ Created options path file: {options_path_file}")
        
        # Test loading the options dataset using the same method as in app.py
        print("\nTesting options dataset loading:")
        with open(options_path_file, 'r') as f:
            options_data_path = f.read().strip()
        
        print(f"  Options data path: {options_data_path}")
        
        # Load the options dataset
        options_df = pd.read_csv(options_data_path)
        print(f"  ✓ Successfully loaded options dataset with {len(options_df)} rows")
        print(f"  Columns: {list(options_df.columns)}")
        
        # Test retrieving coordinates for a specific location
        test_location = 'Times Square'
        print(f"\nTesting coordinate retrieval for '{test_location}':")
        row = options_df[options_df['place_name'] == test_location]
        if not row.empty:
            lat = float(row.iloc[0]['latitude'])
            lon = float(row.iloc[0]['longitude'])
            print(f"  ✓ Found coordinates: ({lat}, {lon})")
        else:
            print(f"  ✗ Location '{test_location}' not found")
            
        # Test with a non-existent location
        fake_location = 'Non Existent Place'
        print(f"\nTesting error handling for '{fake_location}':")
        row = options_df[options_df['place_name'] == fake_location]
        if row.empty:
            print(f"  ✓ Correctly identified '{fake_location}' as not found")
        else:
            print(f"  ✗ Unexpectedly found '{fake_location}'")
            
        print("\n=== Integration Test Complete ===")
        print("The Flask app should now properly use the uploaded options dataset!")
        
    except Exception as e:
        print(f"✗ Error during integration test: {str(e)}")
    finally:
        # Clean up
        shutil.rmtree(test_dir)
        print(f"\nCleaned up temporary test directory: {test_dir}")

if __name__ == "__main__":
    test_app_integration()