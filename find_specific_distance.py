#!/usr/bin/env python3
"""
Script to find what coordinates produce exactly 1739.55 km
"""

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

def reverse_engineer_distance(target_distance):
    """
    Try to find coordinates that produce the target distance
    """
    print(f"=== Reverse Engineering {target_distance} km ===\n")
    
    # Let's try some systematic approaches
    
    # 1. Try coordinates that might be realistic for producing this distance
    test_cases = [
        # Possible intercontinental distances
        ((0, 0), (15, 0)),      # 15° along equator
        ((0, 0), (0, 15)),      # 15° longitude at equator
        ((40, -74), (51, -0.1)), # NYC-ish to London-ish
        ((34, -118), (40, -74)), # LA-ish to NYC-ish
        ((37, -122), (48, 2.3)), # SF-ish to Paris-ish
    ]
    
    closest_distance = None
    closest_coords = None
    min_diff = float('inf')
    
    for i, (coord1, coord2) in enumerate(test_cases, 1):
        lat1, lon1 = coord1
        lat2, lon2 = coord2
        
        distance = haversine_distance(lat1, lon1, lat2, lon2)
        diff = abs(distance - target_distance)
        
        print(f"{i}. ({lat1}, {lon1}) → ({lat2}, {lon2}): {distance:.2f} km (diff: {diff:.2f} km)")
        
        if diff < min_diff:
            min_diff = diff
            closest_distance = distance
            closest_coords = (coord1, coord2)
    
    print(f"\nClosest match: {closest_distance:.2f} km (diff: {min_diff:.2f} km)")
    print(f"Coordinates: {closest_coords[0]} → {closest_coords[1]}")
    
    # Calculate fare for this distance
    distance_cost = closest_distance * 1.50
    print(f"Distance cost (@$1.50/km): ${distance_cost:.2f}")
    
    return closest_coords, closest_distance

def check_if_rounded_value(target_str):
    """
    Check if 1739.55 might be a rounded value of something else
    """
    print(f"\n=== Checking if 1739.55 is a rounded value ===\n")
    
    # Check nearby values that might round to 1739.55
    candidates = [1739.545, 1739.554, 1739.555]
    
    for candidate in candidates:
        rounded = round(candidate, 2)
        if rounded == 1739.55:
            print(f"{candidate} rounds to {rounded}")
            
            # Calculate fare for this candidate
            distance_cost = candidate * 1.50
            rounded_cost = round(distance_cost, 2)
            print(f"Distance cost (@$1.50/km): ${distance_cost:.5f} (rounded: ${rounded_cost:.2f})")

if __name__ == "__main__":
    target = 1739.55
    
    # Try to reverse engineer the distance
    coords, distance = reverse_engineer_distance(target)
    
    # Check if it's a rounded value
    check_if_rounded_value(str(target))
    
    print(f"\n=== Analysis ===")
    print(f"If you're seeing 'Distance Cost (1739.55 km)' on the web page:")
    print(f"This suggests the system is calculating a distance of 1739.55 km")
    print(f"At $1.50/km, this would result in a distance cost of ${1739.55 * 1.5:.2f}")
    print(f"\nPossible causes:")
    print(f"1. Very distant locations (intercontinental)")
    print(f"2. Incorrect coordinate values (possibly swapped lat/lon)")
    print(f"3. A specific pair of locations that happen to be this distance apart")