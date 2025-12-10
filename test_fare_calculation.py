#!/usr/bin/env python3
"""
Test script to verify the fare calculation feature
"""

import requests
import json

def test_fare_calculation():
    print("=== Testing Fare Calculation Feature ===\n")
    
    # Test data
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'Empire State Building',
        'time_of_day': 'Evening'
    }
    
    try:
        # Make POST request to prediction endpoint
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            try:
                result = response.json()
                print(f"Response JSON: {json.dumps(result, indent=2)}")
                
                if result.get('status') == 'success':
                    print("\n✓ Prediction successful!")
                    print(f"  Duration: {result['duration']} minutes")
                    print(f"  Pickup coords: {result['pickup_coords']}")
                    print(f"  Drop coords: {result['drop_coords']}")
                    print(f"  Time of day: {result['time_of_day']}")
                    
                    # Calculate distance using the coordinates
                    import math
                    pickup_coords = result['pickup_coords']
                    drop_coords = result['drop_coords']
                    
                    # Haversine formula
                    R = 6371  # Earth radius in kilometers
                    dLat = math.radians(drop_coords[0] - pickup_coords[0])
                    dLon = math.radians(drop_coords[1] - pickup_coords[1])
                    a = (math.sin(dLat/2) * math.sin(dLat/2) + 
                         math.cos(math.radians(pickup_coords[0])) * math.cos(math.radians(drop_coords[0])) * 
                         math.sin(dLon/2) * math.sin(dLon/2))
                    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
                    distance = R * c
                    
                    print(f"\nCalculated Distance: {distance:.2f} km")
                    
                    # Simple fare calculation
                    base_fare = 3.00
                    distance_cost = distance * 1.50
                    time_premium = {'Morning': 1.0, 'Afternoon': 1.2, 'Evening': 1.5, 'Night': 1.8}[result['time_of_day']]
                    subtotal = base_fare + distance_cost + time_premium
                    tax = subtotal * 0.085
                    total_fare = subtotal + tax
                    
                    print(f"\nFare Breakdown:")
                    print(f"  Base Fare: ${base_fare:.2f}")
                    print(f"  Distance Cost: ${distance_cost:.2f}")
                    print(f"  Time Premium: ${time_premium:.2f}")
                    print(f"  Tax (8.5%): ${tax:.2f}")
                    print(f"  Total Fare: ${total_fare:.2f}")
                    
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
    test_fare_calculation()