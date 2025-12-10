#!/usr/bin/env python3
"""
Script to reproduce the specific distance issue you're seeing
"""

import math
import requests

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

def test_specific_web_scenario():
    """
    Test the specific scenario that might be causing the 1739.55 km issue
    """
    print("=== Testing Specific Web Scenario ===\n")
    
    # Let's try to understand what inputs would produce 1739.55 km
    # We'll systematically test different location combinations
    
    # First, let's check if we can reproduce the exact web behavior
    print("1. Testing with predefined locations from our system:")
    
    # Locations defined in our system
    locations = {
        'Times Square': (40.7580, -73.9855),
        'Empire State Building': (40.7484, -73.9857),
        'Central Park': (40.7812, -73.9665),
        'Brooklyn Bridge': (40.7061, -73.9969),
        'Union Station': (34.0560, -118.2340),
        'City Hall': (34.0530, -118.2440),
        'Santa Monica Pier': (34.0080, -118.4960),
        'Hollywood Boulevard': (34.0920, -118.3280),
        'Golden Gate Park': (37.7700, -122.4470),
        'Fisherman\'s Wharf': (37.8020, -122.4080)
    }
    
    # Test all combinations to see if any produce ~1739.55 km
    target_distance = 1739.55
    tolerance = 5  # km
    
    matches = []
    
    location_names = list(locations.keys())
    for i, loc1_name in enumerate(location_names):
        for j, loc2_name in enumerate(location_names):
            if i >= j:  # Avoid duplicates and self-comparisons
                continue
                
            coord1 = locations[loc1_name]
            coord2 = locations[loc2_name]
            
            lat1, lon1 = coord1
            lat2, lon2 = coord2
            
            distance = haversine_distance(lat1, lon1, lat2, lon2)
            
            if abs(distance - target_distance) <= tolerance:
                matches.append({
                    'loc1': loc1_name,
                    'coord1': coord1,
                    'loc2': loc2_name,
                    'coord2': coord2,
                    'distance': distance
                })
                print(f"  MATCH: {loc1_name} → {loc2_name}: {distance:.2f} km")
    
    if not matches:
        print("  No predefined location pairs produce ~1739.55 km")
    
    print("\n2. Testing with intercontinental distances that might produce this value:")
    
    # Try some intercontinental pairs
    intercontinental_pairs = [
        ('New York', (40.7128, -74.0060), 'London', (51.5074, -0.1278)),
        ('Los Angeles', (34.0522, -118.2437), 'London', (51.5074, -0.1278)),
        ('San Francisco', (37.7749, -122.4194), 'London', (51.5074, -0.1278)),
        ('New York', (40.7128, -74.0060), 'Tokyo', (35.6762, 139.6503)),
        ('Los Angeles', (34.0522, -118.2437), 'Tokyo', (35.6762, 139.6503)),
    ]
    
    for city1_name, coord1, city2_name, coord2 in intercontinental_pairs:
        lat1, lon1 = coord1
        lat2, lon2 = coord2
        
        distance = haversine_distance(lat1, lon1, lat2, lon2)
        diff = abs(distance - target_distance)
        
        print(f"  {city1_name} → {city2_name}: {distance:.2f} km (diff: {diff:.2f} km)")
        
        if diff <= tolerance:
            print(f"  *** CLOSE MATCH ***")
    
    print("\n3. Testing if coordinates might be swapped:")
    
    # Test with swapped coordinates (lat/lon reversed)
    test_coord1 = (10.9590, 78.0780)  # Original
    test_coord2 = (10.9750, 78.0900)  # Original
    
    # Swap them
    swapped_coord1 = (78.0780, 10.9590)  # Swapped
    swapped_coord2 = (78.0900, 10.9750)  # Swapped
    
    original_distance = haversine_distance(test_coord1[0], test_coord1[1], test_coord2[0], test_coord2[1])
    swapped_distance = haversine_distance(swapped_coord1[0], swapped_coord1[1], swapped_coord2[0], swapped_coord2[1])
    
    print(f"  Original coordinates distance: {original_distance:.2f} km")
    print(f"  Swapped coordinates distance: {swapped_distance:.2f} km")
    print(f"  Target distance: {target_distance:.2f} km")
    print(f"  Swapped diff from target: {abs(swapped_distance - target_distance):.2f} km")
    
    if abs(swapped_distance - target_distance) <= tolerance:
        print(f"  *** SWAPPED COORDINATES MAY BE THE ISSUE ***")
    
    print("\n4. Cost calculation for 1739.55 km:")
    distance = 1739.55
    base_fare = 3.00
    distance_cost = distance * 1.50  # $1.50 per km
    time_premium = 1.0  # Assuming no time premium for simplicity
    subtotal = base_fare + distance_cost + time_premium
    tax = subtotal * 0.085  # 8.5% tax
    total_fare = subtotal + tax
    
    print(f"  Distance: {distance:.2f} km")
    print(f"  Base fare: ${base_fare:.2f}")
    print(f"  Distance cost: ${distance_cost:.2f}")
    print(f"  Time premium: ${time_premium:.2f}")
    print(f"  Subtotal: ${subtotal:.2f}")
    print(f"  Tax (8.5%): ${tax:.2f}")
    print(f"  Total fare: ${total_fare:.2f}")

def check_frontend_calculation():
    """
    Check how the frontend might be calculating/displaying the distance
    """
    print("\n" + "="*50)
    print("=== Frontend Distance Calculation Analysis ===\n")
    
    print("In the frontend (templates/index.html), distance is calculated as:")
    print("  const distance = calculateDistance(response.pickup_coords, response.drop_coords);")
    print("  $('#distanceValue').text(distance.toFixed(2));")
    print("  const distanceCost = distance * 1.50;")
    print("  $('#distanceCost').text(fareDetails.distanceCost.toFixed(2));")
    print("")
    print("If you're seeing 'Distance Cost (1739.55 km)', this suggests:")
    print("1. The distance calculation is producing 1739.55 km")
    print("2. This is being displayed in the distanceValue field")
    print("3. The distanceCost would then be 1739.55 * 1.50 = $2609.33")

if __name__ == "__main__":
    test_specific_web_scenario()
    check_frontend_calculation()