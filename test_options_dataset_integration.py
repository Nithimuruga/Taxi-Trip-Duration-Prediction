#!/usr/bin/env python3
"""
Test script to verify the options dataset integration is working correctly
"""

import pandas as pd
import math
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

def test_options_dataset_integration():
    print("=== Testing Options Dataset Integration ===\n")
    
    # Load the sample options dataset
    try:
        options_df = pd.read_csv('sample_options_data.csv')
        print(f"✓ Successfully loaded options dataset with {len(options_df)} locations")
        print(f"Columns: {list(options_df.columns)}")
    except Exception as e:
        print(f"✗ Failed to load options dataset: {str(e)}")
        return
    
    # Test retrieving coordinates for specific locations
    test_locations = ['Times Square', 'Empire State Building', 'Central Park']
    
    print("\nTesting coordinate retrieval:")
    for location in test_locations:
        row = options_df[options_df['place_name'] == location]
        if not row.empty:
            lat = float(row.iloc[0]['latitude'])
            lon = float(row.iloc[0]['longitude'])
            print(f"  {location}: ({lat}, {lon})")
        else:
            print(f"  {location}: NOT FOUND")
    
    # Test distance calculation between two locations
    print("\nTesting distance calculation:")
    pickup_location = 'Times Square'
    drop_location = 'Empire State Building'
    
    # Get coordinates
    pickup_row = options_df[options_df['place_name'] == pickup_location]
    drop_row = options_df[options_df['place_name'] == drop_location]
    
    if not pickup_row.empty and not drop_row.empty:
        pickup_lat = float(pickup_row.iloc[0]['latitude'])
        pickup_lon = float(pickup_row.iloc[0]['longitude'])
        drop_lat = float(drop_row.iloc[0]['latitude'])
        drop_lon = float(drop_row.iloc[0]['longitude'])
        
        # Calculate distance
        distance = haversine_distance(pickup_lat, pickup_lon, drop_lat, drop_lon)
        print(f"  {pickup_location} → {drop_location}: {distance:.2f} km")
        
        # Calculate mock fare
        base_fare = 3.00
        distance_cost = distance * 1.50
        time_premium = 1.0  # Assuming default time
        subtotal = base_fare + distance_cost + time_premium
        tax = subtotal * 0.085
        total_fare = subtotal + tax
        
        print(f"  Estimated fare: ${total_fare:.2f}")
    else:
        print("  Could not calculate distance - locations not found")
    
    # Test with non-existent location
    print("\nTesting error handling for non-existent location:")
    fake_location = 'Fake Place'
    fake_row = options_df[options_df['place_name'] == fake_location]
    if fake_row.empty:
        print(f"  Correctly identified '{fake_location}' as not found in dataset")
    else:
        print(f"  ERROR: '{fake_location}' was found unexpectedly")
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    test_options_dataset_integration()