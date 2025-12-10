#!/usr/bin/env python3
"""
Debug script to understand the distance calculation discrepancy
"""

import math
import requests
import json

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

def debug_prediction_request():
    print("=== Debugging Distance Calculation ===\n")
    
    # Test with various locations to see what might produce 1739.55 km
    test_cases = [
        # Real locations that might produce that distance
        {
            'name': 'New York to London',
            'pickup': 'Times Square',
            'drop': 'London',
            'coords': [(40.7580, -73.9855), (51.5074, -0.1278)]
        },
        {
            'name': 'Los Angeles to London',
            'pickup': 'Hollywood Boulevard',
            'drop': 'London',
            'coords': [(34.0920, -118.3280), (51.5074, -0.1278)]
        },
        {
            'name': 'San Francisco to London',
            'pickup': 'Golden Gate Park',
            'drop': 'London',
            'coords': [(37.7700, -122.4470), (51.5074, -0.1278)]
        },
        # Check if there's an issue with coordinate order
        {
            'name': 'Swapped coordinates test',
            'pickup': 'Test Location',
            'drop': 'Test Location 2',
            'coords': [(78.0780, 10.9590), (78.0900, 10.9750)]  # Swapped lat/lng
        }
    ]
    
    print("Testing known distance cases that might result in ~1739.55 km:")
    for i, case in enumerate(test_cases, 1):
        coord1, coord2 = case['coords']
        lat1, lon1 = coord1
        lat2, lon2 = coord2
        
        distance = haversine_distance(lat1, lon1, lat2, lat2)
        print(f"\n{i}. {case['name']}")
        print(f"   Coordinates: ({lat1}, {lon1}) → ({lat2}, {lon2})")
        print(f"   Calculated distance: {distance:.2f} km")
        
        if abs(distance - 1739.55) < 1:  # Within 1 km
            print(f"   *** MATCH FOUND! This might be what's causing the 1739.55 km result ***")
    
    # Test the actual web request
    print("\n" + "="*50)
    print("Testing actual web request...")
    
    # We'll simulate what might be happening in the web app
    test_data = {
        'pickup_place': 'Times Square',
        'drop_place': 'London',
        'time_of_day': 'Morning'
    }
    
    try:
        print("Sending request with sample data...")
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
            
            if result.get('status') == 'success':
                pickup_coords = result['pickup_coords']
                drop_coords = result['drop_coords']
                
                print(f"\nReturned coordinates:")
                print(f"  Pickup: {pickup_coords}")
                print(f"  Drop-off: {drop_coords}")
                
                # Calculate distance with returned coordinates
                distance = haversine_distance(
                    pickup_coords[0], pickup_coords[1],
                    drop_coords[0], drop_coords[1]
                )
                
                print(f"Calculated distance: {distance:.2f} km")
                
                # Calculate fare
                distance_cost = distance * 1.50
                print(f"Distance cost (@$1.50/km): ${distance_cost:.2f}")
                
                if abs(distance - 1739.55) < 1:
                    print("\n*** CONFIRMED: This is likely what's showing 1739.55 km ***")
                    print("*** The locations are very far apart (intercontinental) ***")
            else:
                print(f"Error from server: {result.get('message')}")
        else:
            print(f"HTTP Error: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("Could not connect to the Flask app. Is it running?")
    except Exception as e:
        print(f"Error: {str(e)}")

def check_coordinate_swapping():
    print("\n" + "="*50)
    print("Checking for coordinate swapping issues...")
    
    # Original coordinates from earlier analysis
    original_lat1, original_lon1 = 10.9590, 78.0780
    original_lat2, original_lon2 = 10.9750, 78.0900
    
    # Swapped coordinates (lat/lng switched)
    swapped_lat1, swapped_lon1 = 78.0780, 10.9590
    swapped_lat2, swapped_lon2 = 78.0900, 10.9750
    
    original_distance = haversine_distance(original_lat1, original_lon1, original_lat2, original_lon2)
    swapped_distance = haversine_distance(swapped_lat1, swapped_lon1, swapped_lat2, swapped_lon2)
    
    print(f"Original coordinates distance: {original_distance:.2f} km")
    print(f"Swapped coordinates distance: {swapped_distance:.2f} km")
    print(f"Swapped distance vs 1739.55 km: {abs(swapped_distance - 1739.55):.2f} km difference")
    
    if abs(swapped_distance - 1739.55) < 1:
        print("\n*** ISSUE IDENTIFIED: Coordinates appear to be swapped! ***")
        print("*** (latitude and longitude values have been interchanged) ***")

if __name__ == "__main__":
    debug_prediction_request()
    check_coordinate_swapping()