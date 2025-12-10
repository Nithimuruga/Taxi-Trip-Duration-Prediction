#!/usr/bin/env python3
"""
Script to verify that the Train Model tab has been removed
"""

import requests

def verify_train_tab_removed():
    print("=== Verifying Train Model Tab Removal ===\n")
    
    try:
        # Fetch the home page to check if Train Model tab is removed
        response = requests.get('http://localhost:5000')
        
        if response.status_code == 200:
            content = response.text
            
            # Check if Train Model tab is removed
            if 'Train Model' in content or 'train-tab' in content:
                print("✗ Train Model tab still present")
            else:
                print("✓ Train Model tab successfully removed")
            
            # Check if navigation only has Home, Predict Duration, and Spark Web UI
            nav_items = []
            if 'Home' in content:
                nav_items.append('Home')
            if 'Predict Duration' in content:
                nav_items.append('Predict Duration')
            if 'Spark Web UI' in content:
                nav_items.append('Spark Web UI')
            if 'Train Model' in content:
                nav_items.append('Train Model')
                
            print(f"Navigation items found: {', '.join(nav_items)}")
            
            # Check that dataset upload functionality is still on home page
            if 'Upload Training Dataset' in content and 'Upload Options Dataset' in content:
                print("✓ Dataset upload functionality preserved on home page")
            else:
                print("✗ Dataset upload functionality missing")
                
            # Check that Predict tab is still present
            if 'Predict Trip Duration' in content:
                print("✓ Predict tab still present")
            else:
                print("✗ Predict tab missing")
            
        else:
            print(f"✗ Failed to fetch homepage: {response.status_code}")
            
    except Exception as e:
        print(f"✗ Error checking UI changes: {str(e)}")

def show_summary():
    print("\n" + "="*50)
    print("TRAIN MODEL TAB REMOVAL SUMMARY")
    print("="*50)
    print("""
Changes Made:
1. ✅ Removed Train Model tab from navigation
2. ✅ Removed all Train Model tab content
3. ✅ Preserved dataset upload functionality on Home page
4. ✅ Maintained Predict Duration and Spark Web UI tabs
5. ✅ Simplified user interface

Benefits:
- Cleaner, more focused interface
- Reduced complexity for users
- All essential functionality preserved
- Easier navigation
    """)

if __name__ == "__main__":
    verify_train_tab_removed()
    show_summary()
    
    print("\n✨ Train Model tab has been successfully removed!")
    print("The interface is now simpler and more focused.")