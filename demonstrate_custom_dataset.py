#!/usr/bin/env python3
"""
Demonstration script showing how to use a custom options dataset
"""

import requests
import time
import os

def demonstrate_custom_dataset():
    print("=== Demonstrating Custom Options Dataset Usage ===\n")
    
    # Show the custom dataset
    print("1. Custom options dataset (custom_options_example.csv):")
    with open('custom_options_example.csv', 'r') as f:
        content = f.read()
        print(content)
    
    # Upload the custom options dataset
    print("2. Uploading custom options dataset...")
    try:
        with open('custom_options_example.csv', 'rb') as f:
            files = {'options_file': f}
            response = requests.post('http://localhost:5000/upload_options', files=files)
            
        if response.status_code == 200:
            print("   ✓ Custom options dataset uploaded successfully")
        else:
            print(f"   ✗ Upload failed with status code: {response.status_code}")
            return
    except Exception as e:
        print(f"   ✗ Upload failed: {str(e)}")
        return
    
    # Wait for upload to process
    time.sleep(1)
    
    # Test prediction with locations from the custom dataset
    print("\n3. Testing prediction with custom dataset locations...")
    test_cases = [
        {
            'pickup': 'Downtown Office',
            'drop': 'Airport Terminal',
            'time': 'Morning',
            'description': 'Office to airport trip'
        },
        {
            'pickup': 'University Campus',
            'drop': 'Shopping Mall',
            'time': 'Afternoon',
            'description': 'Campus to shopping trip'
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
                    print(f"     ✓ Success!")
                    print(f"     Predicted duration: {result['duration']} minutes")
                    print(f"     Pickup coords: ({result['pickup_coords'][0]:.4f}, {result['pickup_coords'][1]:.4f})")
                    print(f"     Drop coords: ({result['drop_coords'][0]:.4f}, {result['drop_coords'][1]:.4f})")
                else:
                    print(f"     ✗ Error: {result['message']}")
            else:
                print(f"     ✗ HTTP Error: {response.status_code}")
        except Exception as e:
            print(f"     ✗ Request failed: {str(e)}")
    
    # Show that locations from the previous dataset no longer work
    print("\n4. Verifying that previous dataset locations no longer work...")
    data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Empire State Building',
        'time_of_day': 'Morning'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=data)
        
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'error':
                print("   ✓ Correctly rejected previous dataset locations")
                print(f"     Error: {result['message']}")
            else:
                print("   ✗ Unexpectedly accepted previous dataset locations")
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Request failed: {str(e)}")
    
    print("\n=== Demonstration Complete ===")
    print("You can now use any custom options dataset with your own locations!")
    print("Just make sure it has 'place_name', 'latitude', and 'longitude' columns.")

if __name__ == "__main__":
    demonstrate_custom_dataset()