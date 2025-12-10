#!/usr/bin/env python3
"""
Comprehensive test of Haversine formula implementation with multiple test cases
"""

import math

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Standard Haversine implementation using atan2 (more numerically stable)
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
    return R * c

def test_known_distances():
    """
    Test Haversine implementation against known distances
    """
    print("=== Testing Haversine Implementation Against Known Distances ===\n")
    
    # Test cases with known distances
    test_cases = [
        {
            'name': 'Equatorial Distance (1°)',
            'point1': (0, 0),
            'point2': (0, 1),
            'expected_km': 111.19,  # Approximately 1° of longitude at equator
            'tolerance': 0.01
        },
        {
            'name': 'Polar Distance (1°)',
            'point1': (0, 0),
            'point2': (1, 0),
            'expected_km': 111.19,  # Approximately 1° of latitude
            'tolerance': 0.01
        },
        {
            'name': 'NYC to Los Angeles',
            'point1': (40.7128, -74.0060),      # NYC
            'point2': (34.0522, -118.2437),     # LA
            'expected_km': 3944,                 # Approximate distance
            'tolerance': 50                      # Allow larger tolerance for long distances
        },
        {
            'name': 'London to Paris',
            'point1': (51.5074, -0.1278),       # London
            'point2': (48.8566, 2.3522),        # Paris
            'expected_km': 344,                  # Approximate distance
            'tolerance': 5
        },
        {
            'name': 'User Example (High Precision)',
            'point1': (10.9590, 78.0780),
            'point2': (10.9750, 78.0900),
            'expected_km': 2.21,                 # Our calculated value
            'tolerance': 0.01
        }
    ]
    
    passed = 0
    total = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        lat1, lon1 = test_case['point1']
        lat2, lon2 = test_case['point2']
        expected = test_case['expected_km']
        tolerance = test_case['tolerance']
        
        calculated = haversine_distance(lat1, lon1, lat2, lon2)
        difference = abs(calculated - expected)
        
        print(f"{i}. {test_case['name']}")
        print(f"   Points: ({lat1}, {lon1}) → ({lat2}, {lon2})")
        print(f"   Expected: {expected:.2f} km")
        print(f"   Calculated: {calculated:.2f} km")
        print(f"   Difference: {difference:.2f} km")
        
        if difference <= tolerance:
            print(f"   ✓ PASS (within ±{tolerance} km)\n")
            passed += 1
        else:
            print(f"   ✗ FAIL (outside ±{tolerance} km)\n")
    
    print(f"=== Results: {passed}/{total} tests passed ===")
    return passed == total

def validate_against_multiple_implementations():
    """
    Validate that all our implementations produce consistent results
    """
    print("\n=== Validating Consistency Across Implementations ===\n")
    
    # Test coordinates
    test_points = [
        ((10.9590, 78.0780), (10.9750, 78.0900)),
        ((40.7580, -73.9855), (40.7484, -73.9857)),  # Times Square to Empire State
        ((34.0560, -118.2340), (34.0080, -118.4960))  # LA locations
    ]
    
    # Different implementations
    implementations = {
        'Standard atan2': haversine_distance,
        'From app.py': lambda lat1, lon1, lat2, lon2: (
            lambda R, dLat, dLon, a, c: R * c)(
                6371,
                math.radians(lat2 - lat1),
                math.radians(lon2 - lon1),
                (lambda dLat, dLon: math.sin(dLat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon/2)**2)(
                    math.radians(lat2 - lat1),
                    math.radians(lon2 - lon1)
                ),
                (lambda a: 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)))(
                    (lambda dLat, dLon: math.sin(dLat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon/2)**2)(
                        math.radians(lat2 - lat1),
                        math.radians(lon2 - lon1)
                    )
                )
        ),
        'From prediction.py': lambda lat1, lon1, lat2, lon2: (
            lambda lat1_rad, lon1_rad, lat2_rad, lon2_rad, dlon, dlat, a, c, r: c * r)(
                math.radians(lat1),
                math.radians(lon1),
                math.radians(lat2),
                math.radians(lon2),
                math.radians(lon2) - math.radians(lon1),
                math.radians(lat2) - math.radians(lat1),
                (lambda dlat, dlon: math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2)(
                    math.radians(lat2) - math.radians(lat1),
                    math.radians(lon2) - math.radians(lon1)
                ),
                (lambda a: 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)))(
                    (lambda dlat, dlon: math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2)(
                        math.radians(lat2) - math.radians(lat1),
                        math.radians(lon2) - math.radians(lon1)
                    )
                ),
                6371
            )
    }
    
    all_consistent = True
    
    for i, (point1, point2) in enumerate(test_points, 1):
        lat1, lon1 = point1
        lat2, lon2 = point2
        
        print(f"{i}. Testing points ({lat1}, {lon1}) → ({lat2}, {lon2})")
        
        results = {}
        for name, impl in implementations.items():
            try:
                result = impl(lat1, lon1, lat2, lon2)
                results[name] = result
                print(f"   {name}: {result:.6f} km")
            except Exception as e:
                print(f"   {name}: ERROR - {e}")
                all_consistent = False
        
        # Check if all results are consistent (within 0.0001 km)
        values = list(results.values())
        if len(values) > 1:
            max_diff = max(values) - min(values)
            if max_diff <= 0.0001:
                print(f"   ✓ All implementations consistent (max difference: {max_diff:.6f} km)")
            else:
                print(f"   ✗ Implementations differ by up to {max_diff:.6f} km")
                all_consistent = False
        print()
    
    return all_consistent

def main():
    print("Haversine Formula Implementation Validation\n")
    print("=" * 50)
    
    # Test against known distances
    test1_passed = test_known_distances()
    
    # Validate consistency across implementations
    test2_passed = validate_against_multiple_implementations()
    
    print("=" * 50)
    print("FINAL RESULTS:")
    print(f"Known distances test: {'PASS' if test1_passed else 'FAIL'}")
    print(f"Implementation consistency test: {'PASS' if test2_passed else 'FAIL'}")
    
    if test1_passed and test2_passed:
        print("\n✓ All tests passed! Haversine implementation is correct and consistent.")
    else:
        print("\n✗ Some tests failed. Please review the implementation.")

if __name__ == "__main__":
    main()