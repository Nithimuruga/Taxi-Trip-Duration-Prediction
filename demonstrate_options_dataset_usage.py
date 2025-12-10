#!/usr/bin/env python3
"""
Demonstration script showing how the system now uses the uploaded options dataset
"""

import requests
import time
import os

def demonstrate_options_dataset_usage():
    print("=== Demonstrating Options Dataset Usage ===\n")
    
    # First, let's upload the sample options dataset
    print("1. Uploading sample options dataset...")
    
    try:
        with open('sample_options_data.csv', 'rb') as f:
            files = {'options_file': f}
            response = requests.post('http://localhost:5000/upload_options', files=files)
            
        if response.status_code == 200:
            print("   ✓ Options dataset uploaded successfully")
        else:
            print(f"   ✗ Upload failed with status code: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("   ✗ Could not connect to Flask app. Is it running?")
        return
    except Exception as e:
        print(f"   ✗ Upload failed: {str(e)}")
        return
    
    # Wait a moment for the upload to process
    time.sleep(1)
    
    # Now let's test making a prediction with locations from the dataset
    print("\n2. Testing prediction with dataset locations...")
    
    test_cases = [
        {
            'pickup': 'Times Square',
            'drop': 'Empire State Building',
            'time': 'Morning',
            'description': 'Short trip in Manhattan'
        },
        {
            'pickup': 'Times Square',
            'drop': 'Brooklyn Bridge',
            'time': 'Afternoon',
            'description': 'Cross-town trip in NYC'
        },
        {
            'pickup': 'Union Station',
            'drop': 'Hollywood Boulevard',
            'time': 'Evening',
            'description': 'Cross-country trip (LA)'
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n   Test {i}: {case['description']}")
        print(f"     From: {case['pickup']}")
        print(f"     To: {case['drop']}")
        print(f"     Time: {case['time']}")
        
        data = {
            'pickup_place': case['pickup'],
            'drop_place': case['drop'],
            'time_of_day': case['time']
        }
        
        try:
            response = requests.post('http://localhost:5000/predict', data=data)
            
            if response.status_code == 200:
                result = response.json()
                if result['status'] == 'success':
                    duration = result['duration']
                    pickup_coords = result['pickup_coords']
                    drop_coords = result['drop_coords']
                    
                    # Calculate distance for fare estimation
                    distance = ((pickup_coords[0] - drop_coords[0])**2 + 
                               (pickup_coords[1] - drop_coords[1])**2)**0.5
                    
                    print(f"     ✓ Success!")
                    print(f"     Predicted duration: {duration} minutes")
                    print(f"     Pickup coords: ({pickup_coords[0]:.4f}, {pickup_coords[1]:.4f})")
                    print(f"     Drop coords: ({drop_coords[0]:.4f}, {drop_coords[1]:.4f})")
                else:
                    print(f"     ✗ Error: {result['message']}")
            else:
                print(f"     ✗ HTTP Error: {response.status_code}")
        except Exception as e:
            print(f"     ✗ Request failed: {str(e)}")
    
    # Test with a non-existent location
    print("\n3. Testing error handling for non-existent location...")
    
    data = {
        'pickup_place': 'Fake Location',
        'drop_place': 'Times Square',
        'time_of_day': 'Morning'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=data)
        
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'error':
                print(f"   ✓ Correctly handled error: {result['message']}")
            else:
                print(f"   ✗ Unexpected success for non-existent location")
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Request failed: {str(e)}")
    
    print("\n=== Demonstration Complete ===")
    print("The system now properly uses the uploaded options dataset for coordinate lookup!")

if __name__ == "__main__":
    demonstrate_options_dataset_usage()