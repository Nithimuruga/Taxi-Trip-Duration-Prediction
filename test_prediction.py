#!/usr/bin/env python3
"""
Test script to verify the prediction endpoint works correctly
"""

import requests
import json

def test_prediction():
    print("=== Testing Prediction Endpoint ===\n")
    
    # Test data
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Empire State Building',
        'time_of_day': 'Morning'
    }
    
    try:
        # Make POST request to prediction endpoint
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            try:
                result = response.json()
                print(f"Response JSON: {json.dumps(result, indent=2)}")
                
                if result.get('status') == 'success':
                    print("\n✓ Prediction successful!")
                    print(f"  Duration: {result['duration']} minutes")
                    print(f"  Pickup coords: {result['pickup_coords']}")
                    print(f"  Drop coords: {result['drop_coords']}")
                else:
                    print(f"\n✗ Prediction failed: {result.get('message', 'Unknown error')}")
                    
            except json.JSONDecodeError:
                print(f"Response Text: {response.text}")
                print("\n✗ Failed to parse JSON response")
        else:
            print(f"Response Text: {response.text}")
            print(f"\n✗ HTTP Error: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("✗ Connection Error: Unable to connect to the Flask application")
        print("  Please make sure the Flask app is running on http://localhost:5000")
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")

if __name__ == "__main__":
    test_prediction()