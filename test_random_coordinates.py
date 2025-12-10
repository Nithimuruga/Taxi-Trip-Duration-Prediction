#!/usr/bin/env python3
"""
Test script to verify the random coordinate generation issue
"""

import math
import requests
import random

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

def test_random_coordinates():
    print("=== Testing Random Coordinate Generation ===\n")
    
    # Test what happens when we use random coordinates in the ranges specified
    # Latitudes: 25 to 45
    # Longitudes: -125 to -70
    
    print("Generating random coordinates and calculating distances:")
    distances = []
    
    for i in range(10):
        lat1 = random.uniform(25, 45)
        lon1 = random.uniform(-125, -70)
        lat2 = random.uniform(25, 45)
        lon2 = random.uniform(-125, -70)
        
        distance = haversine_distance(lat1, lon1, lat2, lon2)
        distances.append(distance)
        
        print(f"{i+1}. ({lat1:.4f}, {lon1:.4f}) → ({lat2:.4f}, {lon2:.4f}): {distance:.2f} km")
    
    avg_distance = sum(distances) / len(distances)
    max_distance = max(distances)
    min_distance = min(distances)
    
    print(f"\nStatistics:")
    print(f"Average distance: {avg_distance:.2f} km")
    print(f"Maximum distance: {max_distance:.2f} km")
    print(f"Minimum distance: {min_distance:.2f} km")
    
    # Check how many are around 1739.55 km
    near_1739 = [d for d in distances if abs(d - 1739.55) < 100]
    print(f"\nDistances near 1739.55 km (±100km): {len(near_1739)} out of 10")
    
    # Test with actual web request using unknown locations
    print("\n" + "="*50)
    print("Testing web request with unknown locations...")
    
    test_data = {
        'pickup_place': 'Unknown Location A',
        'drop_place': 'Unknown Location B',
        'time_of_day': 'Morning'
    }
    
    try:
        print("Sending request with unknown locations...")
        response = requests.post('http://localhost:5000/predict', data=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response status: {result.get('status')}")
            
            if result.get('status') == 'success':
                pickup_coords = result['pickup_coords']
                drop_coords = result['drop_coords']
                duration = result['duration']
                
                print(f"Pickup coordinates: ({pickup_coords[0]:.4f}, {pickup_coords[1]:.4f})")
                print(f"Drop coordinates: ({drop_coords[0]:.4f}, {drop_coords[1]:.4f})")
                
                distance = haversine_distance(
                    pickup_coords[0], pickup_coords[1],
                    drop_coords[0], drop_coords[1]
                )
                
                print(f"Calculated distance: {distance:.2f} km")
                print(f"Returned duration: {duration:.2f} minutes")
                
                # Calculate fare
                distance_cost = distance * 1.50
                print(f"Distance cost (@$1.50/km): ${distance_cost:.2f}")
                
                if abs(distance - 1739.55) < 100:
                    print(f"\n*** This could be what's showing ~1739.55 km ***")
        else:
            print(f"HTTP Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("Could not connect to the Flask app. Is it running?")
    except Exception as e:
        print(f"Error: {str(e)}")

def show_available_locations():
    print("\n" + "="*50)
    print("Available predefined locations:")
    
    # These are the locations defined in app.py
    locations = [
        'Times Square',
        'Empire State Building',
        'Central Park',
        'Brooklyn Bridge',
        'Union Station',
        'City Hall',
        'Santa Monica Pier',
        'Hollywood Boulevard',
        'Golden Gate Park',
        'Fisherman\'s Wharf'
    ]
    
    for i, location in enumerate(locations, 1):
        print(f"{i}. {location}")
    
    print("\nNote: Only these locations will produce predictable results.")
    print("Any other location names will generate random coordinates.")

if __name__ == "__main__":
    test_random_coordinates()
    show_available_locations()