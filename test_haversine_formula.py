#!/usr/bin/env python3
"""
Test script to verify Haversine formula implementation with the given coordinates
"""

import math

def haversine_distance_manual(lat1, lon1, lat2, lon2):
    """
    Manual implementation of Haversine formula as provided in the query
    """
    # Convert to radians
    phi1 = lat1 * math.pi / 180  # φ1
    phi2 = lat2 * math.pi / 180  # φ2
    lambda1 = lon1 * math.pi / 180  # λ1
    lambda2 = lon2 * math.pi / 180  # λ2
    
    # Calculate differences
    delta_phi = phi2 - phi1  # Δφ
    delta_lambda = lambda2 - lambda1  # Δλ
    
    # Apply Haversine formula
    a = math.sin(delta_phi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda/2)**2
    c = 2 * math.asin(math.sqrt(a))  # Note: using asin instead of atan2
    R = 6371  # Earth radius in kilometers
    d = R * c
    
    return d

def haversine_distance_atan2(lat1, lon1, lat2, lon2):
    """
    Implementation using atan2 (more numerically stable)
    """
    # Convert to radians
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    # Apply Haversine formula
    a = math.sin(delta_phi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    R = 6371  # Earth radius in kilometers
    d = R * c
    
    return d

def test_haversine_with_given_coordinates():
    print("=== Haversine Formula Validation ===\n")
    
    # Given coordinates
    lat1, lon1 = 10.9590, 78.0780  # Point 1
    lat2, lon2 = 10.9750, 78.0900  # Point 2
    
    print(f"Point 1: ({lat1}, {lon1})")
    print(f"Point 2: ({lat2}, {lon2})\n")
    
    # Step-by-step calculation as provided
    print("Step 1: Convert to radians")
    phi1 = lat1 * math.pi / 180
    phi2 = lat2 * math.pi / 180
    lambda1 = lon1 * math.pi / 180
    lambda2 = lon2 * math.pi / 180
    
    print(f"φ1 = {lat1} × π/180 = {phi1:.4f} rad")
    print(f"φ2 = {lat2} × π/180 = {phi2:.4f} rad")
    print(f"λ1 = {lon1} × π/180 = {lambda1:.4f} rad")
    print(f"λ2 = {lon2} × π/180 = {lambda2:.4f} rad")
    
    delta_phi = phi2 - phi1
    delta_lambda = lambda2 - lambda1
    
    print(f"\nΔφ = {phi2:.4f} - {phi1:.4f} = {delta_phi:.4f} rad")
    print(f"Δλ = {lambda2:.4f} - {lambda1:.4f} = {delta_lambda:.4f} rad")
    
    print("\nStep 2: Apply Haversine Formula")
    a = math.sin(delta_phi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda/2)**2
    print(f"a = sin²(Δφ/2) + cos(φ1) ⋅ cos(φ2) ⋅ sin²(Δλ/2)")
    print(f"a = sin²({delta_phi}/2) + cos({phi1:.4f}) ⋅ cos({phi2:.4f}) ⋅ sin²({delta_lambda}/2)")
    print(f"a = {math.sin(delta_phi/2)**2:.10f} + {math.cos(phi1):.4f} ⋅ {math.cos(phi2):.4f} ⋅ {math.sin(delta_lambda/2)**2:.10f}")
    print(f"a ≈ {a:.10f}")
    
    c = 2 * math.asin(math.sqrt(a))
    print(f"\nc = 2 ⋅ arcsin(√a) = 2 ⋅ arcsin(√{a:.10f}) ≈ {c:.5f}")
    
    R = 6371  # Earth radius in kilometers
    d = R * c
    print(f"d = {R} ⋅ {c:.5f} ≈ {d:.2f} km")
    
    print(f"\n=== Results ===")
    print(f"Manual calculation (asin): {d:.2f} km")
    
    # Compare with atan2 implementation
    d_atan2 = haversine_distance_atan2(lat1, lon1, lat2, lon2)
    print(f"atan2 implementation: {d_atan2:.2f} km")
    
    # Check if they're close
    difference = abs(d - d_atan2)
    print(f"Difference: {difference:.6f} km")
    
    if difference < 0.01:
        print("✓ Both implementations produce consistent results")
    else:
        print("⚠ Implementations produce different results")
    
    return d

def test_with_existing_implementations():
    print("\n=== Testing with Existing Implementations ===")
    
    # Test with our existing implementations
    lat1, lon1 = 10.9590, 78.0780  # Point 1
    lat2, lon2 = 10.9750, 78.0900  # Point 2
    
    # From app.py backend
    def haversine_app_py(lat1, lon1, lat2, lon2):
        R = 6371  # Earth radius in kilometers
        dLat = math.radians(lat2 - lat1)
        dLon = math.radians(lon2 - lon1)
        a = (math.sin(dLat/2) * math.sin(dLat/2) + 
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * 
             math.sin(dLon/2) * math.sin(dLon/2))
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        return R * c
    
    # From taxi_trip_prediction.py
    def haversine_prediction_py(lat1, lon1, lat2, lon2):
        # Convert decimal degrees to radians 
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        # Haversine formula 
        dlon = lon2 - lon1 
        dlat = lat2 - lat1 
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)) 
        r = 6371  # Radius of earth in kilometers
        return c * r
    
    result_app = haversine_app_py(lat1, lon1, lat2, lon2)
    result_prediction = haversine_prediction_py(lat1, lon1, lat2, lon2)
    
    print(f"App.py implementation: {result_app:.2f} km")
    print(f"Prediction.py implementation: {result_prediction:.2f} km")
    
    # Validate against manual calculation
    manual_result = test_haversine_with_given_coordinates()
    print(f"Manual calculation: {manual_result:.2f} km")
    
    print(f"\nAll implementations are consistent: {abs(result_app - result_prediction) < 0.01 and abs(result_app - manual_result) < 0.01}")

if __name__ == "__main__":
    test_with_existing_implementations()