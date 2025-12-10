#!/usr/bin/env python3
"""
Analyze the user's Haversine calculation to identify discrepancies
"""

import math

def analyze_user_values():
    print("=== Analysis of User's Calculation ===\n")
    
    # User's values from the query
    user_phi1 = 0.1912  # rad
    user_phi2 = 0.1915  # rad
    user_lambda1 = 1.3638  # rad
    user_lambda2 = 1.3640  # rad
    
    print("User's converted radians:")
    print(f"φ1 = {user_phi1:.4f} rad")
    print(f"φ2 = {user_phi2:.4f} rad")
    print(f"λ1 = {user_lambda1:.4f} rad")
    print(f"λ2 = {user_lambda2:.4f} rad\n")
    
    # Calculate what the user's values should be
    actual_phi1 = math.radians(10.9590)
    actual_phi2 = math.radians(10.9750)
    actual_lambda1 = math.radians(78.0780)
    actual_lambda2 = math.radians(78.0900)
    
    print("Actual converted radians:")
    print(f"φ1 = {actual_phi1:.4f} rad (should be {actual_phi1:.10f})")
    print(f"φ2 = {actual_phi2:.4f} rad (should be {actual_phi2:.10f})")
    print(f"λ1 = {actual_lambda1:.4f} rad (should be {actual_lambda1:.10f})")
    print(f"λ2 = {actual_lambda2:.4f} rad (should be {actual_lambda2:.10f})\n")
    
    # Differences
    print("Differences:")
    print(f"φ1 difference: {abs(user_phi1 - actual_phi1):.4f}")
    print(f"φ2 difference: {abs(user_phi2 - actual_phi2):.4f}")
    print(f"λ1 difference: {abs(user_lambda1 - actual_lambda1):.4f}")
    print(f"λ2 difference: {abs(user_lambda2 - actual_lambda2):.4f}\n")
    
    # Recalculate using user's rounded values
    print("Recalculating using user's rounded values:")
    delta_phi = user_phi2 - user_phi1
    delta_lambda = user_lambda2 - user_lambda1
    
    print(f"Δφ = {user_phi2:.4f} - {user_phi1:.4f} = {delta_phi:.4f} rad")
    print(f"Δλ = {user_lambda2:.4f} - {user_lambda1:.4f} = {delta_lambda:.4f} rad")
    
    # User's calculation of 'a'
    a_user = math.sin(delta_phi/2)**2 + math.cos(user_phi1) * math.cos(user_phi2) * math.sin(delta_lambda/2)**2
    print(f"\na = sin²(Δφ/2) + cos(φ1) × cos(φ2) × sin²(Δλ/2)")
    print(f"a = sin²({delta_phi/2:.4f}) + cos({user_phi1:.4f}) × cos({user_phi2:.4f}) × sin²({delta_lambda/2:.4f})")
    print(f"a = {math.sin(delta_phi/2)**2:.10f} + {math.cos(user_phi1):.4f} × {math.cos(user_phi2):.4f} × {math.sin(delta_lambda/2)**2:.10f}")
    print(f"a = {math.sin(delta_phi/2)**2:.10f} + {math.cos(user_phi1) * math.cos(user_phi2):.4f} × {math.sin(delta_lambda/2)**2:.10f}")
    print(f"a = {math.sin(delta_phi/2)**2:.10f} + {math.cos(user_phi1) * math.cos(user_phi2) * math.sin(delta_lambda/2)**2:.10f}")
    print(f"a = {a_user:.10f}")
    
    # User's calculation of 'c'
    c_user = 2 * math.asin(math.sqrt(a_user))
    print(f"\nc = 2 × arcsin(√a) = 2 × arcsin(√{a_user:.10f}) = {c_user:.5f}")
    
    # User's calculation of 'd'
    R = 6371
    d_user = R * c_user
    print(f"\nd = {R} × {c_user:.5f} = {d_user:.2f} km")
    
    print(f"\nUser's reported values:")
    print(f"a = 0.000000032")
    print(f"c = 0.00036")
    print(f"d = 2.29 km")
    
    print(f"\nOur recalculation with user's rounded values:")
    print(f"a = {a_user:.10f}")
    print(f"c = {c_user:.5f}")
    print(f"d = {d_user:.2f} km")
    
    # Calculate with proper precision
    print(f"\nCalculation with proper precision:")
    precise_d = calculate_precise_distance(10.9590, 78.0780, 10.9750, 78.0900)
    print(f"d = {precise_d:.2f} km")
    
    print(f"\nConclusion:")
    print(f"The discrepancy comes from rounding errors in the user's conversion to radians.")
    print(f"With proper precision: {precise_d:.2f} km")
    print(f"With user's rounded values: {d_user:.2f} km")
    print(f"Difference: {abs(precise_d - d_user):.2f} km")

def calculate_precise_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance with full precision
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

if __name__ == "__main__":
    analyze_user_values()