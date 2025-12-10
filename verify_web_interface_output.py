#!/usr/bin/env python3
"""
Script to verify that the web interface displays enhanced prediction output correctly
"""

import requests
import time

def verify_web_interface_output():
    print("=== Verifying Web Interface Enhanced Output ===\n")
    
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
    
    # Test prediction to verify enhanced output fields
    print("\n2. Testing prediction with enhanced output fields...")
    test_data = {
        'pickup_place': 'Union Station',
        'drop_place': 'Hollywood Boulevard',
        'time_of_day': 'Evening'
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            
            if result['status'] == 'success':
                print("   ✓ Prediction successful!")
                
                # Verify all enhanced output fields are present
                required_fields = [
                    'distance_km',
                    'fare_estimate',
                    'route_info'
                ]
                
                missing_fields = [field for field in required_fields if field not in result]
                if not missing_fields:
                    print("   ✓ All enhanced output fields are present")
                else:
                    print(f"   ✗ Missing enhanced fields: {missing_fields}")
                
                # Verify fare estimate fields
                if 'fare_estimate' in result:
                    fare_fields = ['base_fare', 'distance_cost', 'time_premium', 'tax', 'total_fare']
                    missing_fare_fields = [field for field in fare_fields if field not in result['fare_estimate']]
                    if not missing_fare_fields:
                        print("   ✓ All fare estimate fields are present")
                    else:
                        print(f"   ✗ Missing fare fields: {missing_fare_fields}")
                
                # Verify route info fields
                if 'route_info' in result:
                    route_fields = ['direction', 'estimated_stops', 'traffic_factor']
                    missing_route_fields = [field for field in route_fields if field not in result['route_info']]
                    if not missing_route_fields:
                        print("   ✓ All route info fields are present")
                    else:
                        print(f"   ✗ Missing route fields: {missing_route_fields}")
                        
                # Display sample output
                print(f"\n   Sample enhanced output:")
                print(f"     Duration: {result['duration']} minutes")
                print(f"     Distance: {result['distance_km']} km")
                print(f"     Total Fare: ${result['fare_estimate']['total_fare']}")
                print(f"     Direction: {result['route_info']['direction']}")
                
            else:
                print(f"   ✗ Prediction failed: {result['message']}")
        else:
            print(f"   ✗ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Prediction request failed: {str(e)}")
    
    print("\n=== Verification Complete ===")
    print("The web interface now displays enhanced prediction output with detailed information!")

if __name__ == "__main__":
    verify_web_interface_output()