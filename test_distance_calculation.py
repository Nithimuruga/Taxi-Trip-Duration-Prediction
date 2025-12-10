#!/usr/bin/env python3
"""
Test script to verify the distance calculation accuracy
"""

import requests
import math

def haversine_distance(lat1, lon1, lat2, lon2):
    """Calculate the great circle distance between two points on the earth"""
    R = 6371  # Earth radius in kilometers
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)
    a = (math.sin(dLat/2) * math.sin(dLat/2) + 
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * 
         math.sin(dLon/2) * math.sin(dLon/2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def test_distance_calculation():
    print("=== Testing Distance Calculation Accuracy ===\n")
    
    # Test with known locations
    test_cases = [
        {
            'name': 'Times Square to Empire State Building',
            'pickup': 'Times Square',
            'drop': 'Empire State Building',
            'pickup_coords': (40.7580, -73.9855),
            'drop_coords': (40.7484, -73.9857)
        },
        {
            'name': 'Central Park to Brooklyn Bridge',
            'pickup': 'Central Park',
            'drop': 'Brooklyn Bridge',
            'pickup_coords': (40.7812, -73.9665),
            'drop_coords': (40.7061, -73.9969)
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"{i}. Testing: {test_case['name']}")
        print(f"   Pickup: {test_case['pickup_coords']}")
        print(f"   Drop-off: {test_case['drop_coords']}")
        
        # Calculate expected distance using Haversine formula
        expected_distance = haversine_distance(
            test_case['pickup_coords'][0], test_case['pickup_coords'][1],
            test_case['drop_coords'][0], test_case['drop_coords'][1]
        )
        print(f"   Expected distance: {expected_distance:.2f} km")
        
        # Test the actual prediction endpoint
        test_data = {
            'pickup_place': test_case['pickup'],
            'drop_place': test_case['drop'],
            'time_of_day': 'Morning'
        }
        
        try:
            response = requests.post('http://localhost:5000/predict', data=test_data)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('status') == 'success':
                    # Calculate distance from returned coordinates
                    returned_distance = haversine_distance(
                        result['pickup_coords'][0], result['pickup_coords'][1],
                        result['drop_coords'][0], result['drop_coords'][1]
                    )
                    print(f"   Returned distance: {returned_distance:.2f} km")
                    
                    # Check if they match (within a small tolerance)
                    if abs(expected_distance - returned_distance) < 0.01:
                        print("   ✓ Distance calculation is correct!\n")
                    else:
                        print(f"   ✗ Distance mismatch: {abs(expected_distance - returned_distance):.4f} km difference\n")
                else:
                    print(f"   ✗ Prediction failed: {result.get('message', 'Unknown error')}\n")
            else:
                print(f"   ✗ HTTP Error: {response.status_code}\n")
        except Exception as e:
            print(f"   ✗ Error: {str(e)}\n")
    
    print("=== Distance Calculation Test Complete ===")

if __name__ == "__main__":
    test_distance_calculation()