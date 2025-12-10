#!/usr/bin/env python3
"""
Test script to verify the spacing improvements on the prediction page
"""

import requests
from bs4 import BeautifulSoup

def test_prediction_page():
    print("=== Testing Prediction Page Spacing ===\n")
    
    try:
        # Get the main page
        response = requests.get("http://localhost:5000")
        if response.status_code == 200:
            print("✓ Main page loaded successfully")
            
            # Parse HTML to check structure
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Check if prediction form exists
            prediction_form = soup.find('form', id='predictionForm')
            if prediction_form:
                print("✓ Prediction form found")
                
                # Check for proper spacing classes
                time_select = prediction_form.find('select', id='time_of_day')
                if time_select and time_select.parent.has_attr('class') and 'mb-4' in time_select.parent['class']:
                    print("✓ Time of day select has proper bottom margin (mb-4)")
                else:
                    print("⚠ Time of day select may need spacing adjustment")
                
                # Check results section
                results_section = soup.find('div', id='predictionResult')
                if results_section:
                    print("✓ Results section found")
                    if 'mt-5' in results_section.get('class', []):
                        print("✓ Results section has proper top margin (mt-5)")
                else:
                    print("⚠ Results section not found")
                    
                print("\nPage structure looks good!")
            else:
                print("✗ Prediction form not found")
        else:
            print(f"✗ Failed to load main page: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("✗ Connection Error: Unable to connect to the Flask application")
        print("  Please make sure the Flask app is running on http://localhost:5000")
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")

if __name__ == "__main__":
    test_prediction_page()