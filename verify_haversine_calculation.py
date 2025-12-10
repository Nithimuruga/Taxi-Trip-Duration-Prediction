#!/usr/bin/env python3
"""
Detailed verification of the Haversine formula calculation
"""

import math

def detailed_haversine_verification(lat1, lon1, lat2, lon2):
    print("=== Detailed Haversine Formula Verification ===\n")
    
    print(f"Input coordinates:")
    print(f"Point 1: ({lat1}, {lon1})")
    print(f"Point 2: ({lat2}, {lon2})\n")
    
    # Step 1: Convert degrees to radians
    print("Step 1: Convert degrees to radians")
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    lambda1 = math.radians(lon1)
    lambda2 = math.radians(lon2)
    
    print(f"φ1 = {lat1}° × π/180 = {phi1:.10f} rad")
    print(f"φ2 = {lat2}° × π/180 = {phi2:.10f} rad")
    print(f"λ1 = {lon1}° × π/180 = {lambda1:.10f} rad")
    print(f"λ2 = {lon2}° × π/180 = {lambda2:.10f} rad\n")
    
    # Step 2: Calculate differences
    print("Step 2: Calculate differences")
    delta_phi = phi2 - phi1
    delta_lambda = lambda2 - lambda1
    
    print(f"Δφ = φ2 - φ1 = {phi2:.10f} - {phi1:.10f} = {delta_phi:.10f} rad")
    print(f"Δλ = λ2 - λ1 = {lambda2:.10f} - {lambda1:.10f} = {delta_lambda:.10f} rad\n")
    
    # Step 3: Calculate components of 'a'
    print("Step 3: Calculate components of 'a'")
    sin_delta_phi_2 = math.sin(delta_phi/2)
    sin_delta_lambda_2 = math.sin(delta_lambda/2)
    cos_phi1 = math.cos(phi1)
    cos_phi2 = math.cos(phi2)
    
    print(f"sin(Δφ/2) = sin({delta_phi:.10f}/2) = sin({delta_phi/2:.10f}) = {sin_delta_phi_2:.10f}")
    print(f"sin(Δλ/2) = sin({delta_lambda:.10f}/2) = sin({delta_lambda/2:.10f}) = {sin_delta_lambda_2:.10f}")
    print(f"cos(φ1) = cos({phi1:.10f}) = {cos_phi1:.10f}")
    print(f"cos(φ2) = cos({phi2:.10f}) = {cos_phi2:.10f}\n")
    
    # Step 4: Calculate 'a'
    print("Step 4: Calculate 'a'")
    sin_squared_delta_phi_2 = sin_delta_phi_2**2
    sin_squared_delta_lambda_2 = sin_delta_lambda_2**2
    cos_product = cos_phi1 * cos_phi2
    
    print(f"sin²(Δφ/2) = ({sin_delta_phi_2:.10f})² = {sin_squared_delta_phi_2:.15f}")
    print(f"cos(φ1) × cos(φ2) = {cos_phi1:.10f} × {cos_phi2:.10f} = {cos_product:.10f}")
    print(f"sin²(Δλ/2) = ({sin_delta_lambda_2:.10f})² = {sin_squared_delta_lambda_2:.15f}")
    print(f"cos(φ1) × cos(φ2) × sin²(Δλ/2) = {cos_product:.10f} × {sin_squared_delta_lambda_2:.15f} = {cos_product * sin_squared_delta_lambda_2:.15f}")
    
    a = sin_squared_delta_phi_2 + cos_product * sin_squared_delta_lambda_2
    print(f"\na = sin²(Δφ/2) + cos(φ1) × cos(φ2) × sin²(Δλ/2)")
    print(f"a = {sin_squared_delta_phi_2:.15f} + {cos_product * sin_squared_delta_lambda_2:.15f} = {a:.15f}\n")
    
    # Step 5: Calculate 'c'
    print("Step 5: Calculate 'c'")
    sqrt_a = math.sqrt(a)
    sqrt_1_minus_a = math.sqrt(1 - a)
    
    print(f"√a = √{a:.15f} = {sqrt_a:.15f}")
    print(f"√(1-a) = √{1-a:.15f} = {sqrt_1_minus_a:.15f}")
    
    # Using atan2 (more numerically stable)
    c_atan2 = 2 * math.atan2(sqrt_a, sqrt_1_minus_a)
    print(f"c (atan2) = 2 × atan2(√a, √(1-a)) = 2 × atan2({sqrt_a:.15f}, {sqrt_1_minus_a:.15f}) = {c_atan2:.15f}")
    
    # Using asin (as in the original query)
    c_asin = 2 * math.asin(sqrt_a)
    print(f"c (asin) = 2 × arcsin(√a) = 2 × arcsin({sqrt_a:.15f}) = {c_asin:.15f}\n")
    
    # Step 6: Calculate distance
    print("Step 6: Calculate distance")
    R = 6371  # Earth radius in kilometers
    d_atan2 = R * c_atan2
    d_asin = R * c_asin
    
    print(f"d (atan2) = {R} × {c_atan2:.15f} = {d_atan2:.10f} km")
    print(f"d (asin) = {R} × {c_asin:.15f} = {d_asin:.10f} km")
    
    return d_atan2, d_asin

def compare_with_user_calculation():
    print("\n=== Comparison with User's Calculation ===\n")
    
    # User's values from the query
    user_a = 0.000000032
    user_c = 0.00036
    user_d = 2.29
    
    print("User's calculation:")
    print(f"a = {user_a}")
    print(f"c = {user_c}")
    print(f"d = {user_d} km\n")
    
    # Our detailed calculation
    lat1, lon1 = 10.9590, 78.0780
    lat2, lon2 = 10.9750, 78.0900
    
    d_atan2, d_asin = detailed_haversine_verification(lat1, lon1, lat2, lon2)
    
    print(f"\nDifference analysis:")
    print(f"Our result (atan2): {d_atan2:.2f} km")
    print(f"Our result (asin): {d_asin:.2f} km")
    print(f"User's result: {user_d:.2f} km")
    print(f"Difference (atan2): {abs(d_atan2 - user_d):.2f} km")
    print(f"Difference (asin): {abs(d_asin - user_d):.2f} km")

if __name__ == "__main__":
    compare_with_user_calculation()