#!/usr/bin/env python3
"""
Demonstration script showing the enhanced prediction output in a user-friendly format
"""

import requests
import json
import time

def demonstrate_enhanced_output():
    print("=== Enhanced Prediction Output Demonstration ===\n")
    
    # Upload the sample options dataset
    print("📁 Uploading sample options dataset...")
    try:
        with open('sample_options_data.csv', 'rb') as f:
            files = {'options_file': f}
            response = requests.post('http://localhost:5000/upload_options', files=files)
            
        if response.status_code == 200:
            print("   ✅ Dataset uploaded successfully!\n")
        else:
            print(f"   ❌ Upload failed with status code: {response.status_code}\n")
            return
    except Exception as e:
        print(f"   ❌ Upload failed: {str(e)}\n")
        return
    
    # Wait for upload to process
    time.sleep(1)
    
    # Test prediction with enhanced output
    print("🚗 Making a prediction with enhanced output...\n")
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Brooklyn Bridge',
        'time_of_day': 'Afternoon'
    }
    
    print(f"📍 Trip: {test_data['pickup_place']} → {test_data['drop_place']}")
    print(f"⏰ Time: {test_data['time_of_day']}\n")
    
    try:
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            
            if result['status'] == 'success':
                print("🎉 Prediction Successful!\n")
                
                # Display trip summary
                print("📋 TRIP SUMMARY")
                print("=" * 30)
                print(f"⏱️  Duration: {result['duration']} minutes")
                print(f"🧭 Distance: {result['distance_km']} km")
                print(f"💵 Total Fare: ${result['fare_estimate']['total_fare']}")
                print(f"↗️  Direction: {result['route_info']['direction']}")
                print(f"🚏 Stops: ~{result['route_info']['estimated_stops']}")
                print(f"🚦 Traffic: {result['route_info']['traffic_factor']}x factor\n")
                
                # Display detailed fare breakdown
                print("💰 FARE BREAKDOWN")
                print("=" * 30)
                fare = result['fare_estimate']
                print(f"起步费 Base Fare:     ${fare['base_fare']}")
                print(f"距离费 Distance:     ${fare['distance_cost']} (${result['distance_km']} km @ $1.50/km)")
                print(f"时段费 Time Premium: ${fare['time_premium']} ({test_data['time_of_day']})")
                print(f"税费 Tax (8.5%):     ${fare['tax']}")
                print("-" * 30)
                print(f"总计 Total:          ${fare['total_fare']}\n")
                
                # Display coordinates
                print("📍 LOCATION COORDINATES")
                print("=" * 30)
                pickup = result['pickup_coords']
                drop = result['drop_coords']
                print(f"出发地 Pickup:  ({pickup[0]:.4f}, {pickup[1]:.4f})")
                print(f"目的地 Drop-off: ({drop[0]:.4f}, {drop[1]:.4f})\n")
                
                # Display route information
                print("🛣️  ROUTE INFORMATION")
                print("=" * 30)
                route = result['route_info']
                print(f"方向 Direction:     {route['direction']}")
                print(f"预估站点 Stops:      {route['estimated_stops']}")
                print(f"交通因子 Traffic:    {route['traffic_factor']}x")
                print(f"时段 Time of Day:   {result['time_of_day']}\n")
                
                print("✨ Enhanced prediction output is working perfectly!")
                
            else:
                print(f"❌ Prediction failed: {result['message']}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Prediction request failed: {str(e)}")

def show_json_structure():
    print("\n" + "="*50)
    print("📊 Enhanced Output JSON Structure")
    print("="*50)
    
    example_output = {
        "status": "success",
        "duration": 12.45,
        "pickup_coords": [40.7580, -73.9855],
        "drop_coords": [40.7061, -73.9969],
        "time_of_day": "Afternoon",
        "distance_km": 5.82,
        "fare_estimate": {
            "base_fare": 3.00,
            "distance_cost": 8.73,
            "time_premium": 1.50,
            "tax": 1.12,
            "total_fare": 14.35
        },
        "route_info": {
            "direction": "Southeast",
            "estimated_stops": 2,
            "traffic_factor": 1.05
        }
    }
    
    print(json.dumps(example_output, indent=2))

if __name__ == "__main__":
    demonstrate_enhanced_output()
    show_json_structure()
    
    print("\n" + "="*50)
    print("🚀 The system now provides rich, detailed prediction outputs!")
    print("You can customize the output format further based on your needs.")