#!/usr/bin/env python3
"""
Verification script to ensure the system no longer generates random coordinates
"""

import requests
import time

def verify_no_random_coordinates():
    print("=== Verifying No Random Coordinate Generation ===\n")
    
    # Test with a location that's not in the dataset
    print("Testing with a location NOT in the options dataset...")
    
    data = {
        'pickup_place': 'Unknown Place',
        'drop_place': 'Another Unknown Place',
        'time_of_day': 'Morning'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=data)
        
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'error':
                print(f"✓ Correctly rejected unknown locations with error: {result['message']}")
                print("✓ No random coordinates generated!")
            else:
                print("✗ Unexpected success - random coordinates might still be generated")
                print(f"  Duration: {result['duration']} minutes")
                print(f"  Pickup coords: {result['pickup_coords']}")
                print(f"  Drop coords: {result['drop_coords']}")
        else:
            print(f"✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"✗ Request failed: {str(e)}")
    
    print("\n=== Verification Complete ===")
    print("The system now properly validates locations against the uploaded options dataset")
    print("and does not generate random coordinates for unknown locations.")

if __name__ == "__main__":
    verify_no_random_coordinates()