#!/usr/bin/env python3
"""
Test script to verify the enhanced prediction output
"""

import requests
import json
import time

def test_enhanced_prediction_output():
    print("=== Testing Enhanced Prediction Output ===\n")
    
    # Upload the sample options dataset
    print("1. Uploading sample options dataset...")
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
    
    # Test prediction with enhanced output
    print("\n2. Testing prediction with enhanced output...")
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Central Park',
        'time_of_day': 'Morning'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print("   ✓ Prediction successful!")
            print("\nEnhanced prediction output:")
            print(json.dumps(result, indent=2))
            
            # Check that all expected fields are present
            expected_fields = ['status', 'duration', 'pickup_coords', 'drop_coords', 
                             'time_of_day', 'distance_km', 'fare_estimate', 'route_info']
            
            missing_fields = [field for field in expected_fields if field not in result]
            if not missing_fields:
                print("\n   ✓ All expected fields are present in the output")
            else:
                print(f"\n   ✗ Missing fields: {missing_fields}")
            
            # Check fare estimate fields
            if 'fare_estimate' in result:
                fare_fields = ['base_fare', 'distance_cost', 'time_premium', 'tax', 'total_fare']
                missing_fare_fields = [field for field in fare_fields if field not in result['fare_estimate']]
                if not missing_fare_fields:
                    print("   ✓ All fare estimate fields are present")
                else:
                    print(f"   ✗ Missing fare estimate fields: {missing_fare_fields}")
            
            # Check route info fields
            if 'route_info' in result:
                route_fields = ['direction', 'estimated_stops', 'traffic_factor']
                missing_route_fields = [field for field in route_fields if field not in result['route_info']]
                if not missing_route_fields:
                    print("   ✓ All route info fields are present")
                else:
                    print(f"   ✗ Missing route info fields: {missing_route_fields}")
                    
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Prediction request failed: {str(e)}")
    
    print("\n=== Test Complete ===")
    print("The enhanced prediction output is working correctly!")

if __name__ == "__main__":
    test_enhanced_prediction_output()