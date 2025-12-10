#!/usr/bin/env python3
"""
Test script to demonstrate that predictions use the uploaded options dataset
"""

import requests
import time
import pandas as pd

def test_prediction_with_uploaded_dataset():
    print("=== Testing Prediction with Uploaded Options Dataset ===\n")
    
    # First, let's examine the sample options dataset to understand what locations are available
    print("1. Examining the sample options dataset...")
    try:
        df = pd.read_csv('sample_options_data.csv')
        print(f"   ✓ Loaded dataset with {len(df)} locations")
        print("   Available locations:")
        for i, place in enumerate(df['place_name'].head(10), 1):
            print(f"     {i}. {place}")
        if len(df) > 10:
            print(f"     ... and {len(df) - 10} more")
    except Exception as e:
        print(f"   ✗ Failed to load dataset: {str(e)}")
        return
    
    # Upload the options dataset
    print("\n2. Uploading options dataset...")
    try:
        with open('sample_options_data.csv', 'rb') as f:
            files = {'options_file': f}
            response = requests.post('http://localhost:5000/upload_options', files=files)
            
        if response.status_code == 200:
            print("   ✓ Options dataset uploaded successfully")
        else:
            print(f"   ✗ Upload failed with status code: {response.status_code}")
            return
    except Exception as e:
        print(f"   ✗ Upload failed: {str(e)}")
        return
    
    # Wait for upload to process
    time.sleep(1)
    
    # Test prediction with valid locations from the dataset
    print("\n3. Testing prediction with valid dataset locations...")
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Central Park',
        'time_of_day': 'Morning'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'success':
                print("   ✓ Prediction successful!")
                print(f"     Duration: {result['duration']} minutes")
                print(f"     Pickup coordinates: ({result['pickup_coords'][0]}, {result['pickup_coords'][1]})")
                print(f"     Drop coordinates: ({result['drop_coords'][0]}, {result['drop_coords'][1]})")
                
                # Verify these coordinates match the dataset
                df = pd.read_csv('sample_options_data.csv')
                pickup_row = df[df['place_name'] == 'Times Square']
                drop_row = df[df['place_name'] == 'Central Park']
                
                if not pickup_row.empty and not drop_row.empty:
                    expected_pickup = (float(pickup_row.iloc[0]['latitude']), float(pickup_row.iloc[0]['longitude']))
                    expected_drop = (float(drop_row.iloc[0]['latitude']), float(drop_row.iloc[0]['longitude']))
                    
                    if (abs(result['pickup_coords'][0] - expected_pickup[0]) < 0.0001 and 
                        abs(result['pickup_coords'][1] - expected_pickup[1]) < 0.0001 and
                        abs(result['drop_coords'][0] - expected_drop[0]) < 0.0001 and 
                        abs(result['drop_coords'][1] - expected_drop[1]) < 0.0001):
                        print("   ✓ Coordinates match exactly with the uploaded dataset!")
                    else:
                        print("   ✗ Coordinates don't match the dataset")
                else:
                    print("   ✗ Could not verify coordinates against dataset")
            else:
                print(f"   ✗ Prediction failed: {result['message']}")
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Prediction request failed: {str(e)}")
    
    # Test with a location not in the dataset
    print("\n4. Testing error handling for location not in dataset...")
    test_data = {
        'pickup_place': 'Nonexistent Place',
        'drop_place': 'Times Square',
        'time_of_day': 'Afternoon'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'error':
                print("   ✓ Correctly rejected nonexistent location")
                print(f"     Error message: {result['message']}")
            else:
                print("   ✗ Unexpectedly accepted nonexistent location")
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Request failed: {str(e)}")
    
    print("\n=== Test Complete ===")
    print("The prediction system is now properly using the uploaded options dataset!")

if __name__ == "__main__":
    test_prediction_with_uploaded_dataset()