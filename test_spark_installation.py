#!/usr/bin/env python3
"""
Test script to verify PySpark installation and Spark Web UI functionality
"""

def test_pyspark_installation():
    print("=== Testing PySpark Installation ===\n")
    
    try:
        # Test 1: Import PySpark
        print("1. Testing PySpark import...")
        import pyspark
        print(f"   ✓ PySpark imported successfully (version: {pyspark.__version__})")
    except ImportError as e:
        print(f"   ✗ Failed to import PySpark: {e}")
        print("   Solution: Run 'pip install pyspark'")
        return False
    except Exception as e:
        print(f"   ✗ Unexpected error importing PySpark: {e}")
        return False
    
    try:
        # Test 2: Import SparkSession
        print("2. Testing SparkSession import...")
        from pyspark.sql import SparkSession
        print("   ✓ SparkSession imported successfully")
    except ImportError as e:
        print(f"   ✗ Failed to import SparkSession: {e}")
        return False
    except Exception as e:
        print(f"   ✗ Unexpected error importing SparkSession: {e}")
        return False
    
    try:
        # Test 3: Create Spark Session
        print("3. Creating Spark session with Web UI...")
        spark = SparkSession.builder \
            .appName("InstallationTest") \
            .config("spark.ui.enabled", "true") \
            .config("spark.ui.port", "4040") \
            .config("spark.sql.adaptive.enabled", "true") \
            .getOrCreate()
        print("   ✓ Spark session created successfully")
        print("   ✓ Spark Web UI enabled on http://localhost:4040")
    except Exception as e:
        print(f"   ✗ Failed to create Spark session: {e}")
        return False
    
    try:
        # Test 4: Simple DataFrame operation
        print("4. Testing basic DataFrame operations...")
        data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
        columns = ["Name", "Age"]
        df = spark.createDataFrame(data, columns)
        
        # Trigger an action to create a job
        row_count = df.count()
        print(f"   ✓ DataFrame created with {row_count} rows")
        
        # Show data to trigger another job
        df.show()
        print("   ✓ Data displayed successfully")
        
    except Exception as e:
        print(f"   ✗ Failed DataFrame operations: {e}")
        spark.stop()
        return False
    
    try:
        # Test 5: Clean up
        print("5. Cleaning up...")
        spark.stop()
        print("   ✓ Spark session stopped successfully")
    except Exception as e:
        print(f"   ! Warning: Error stopping Spark session: {e}")
    
    return True

def show_next_steps():
    print("\n" + "="*50)
    print("NEXT STEPS")
    print("="*50)
    print("""
If all tests passed:
1. Run your main application: python app.py
2. Open http://localhost:4040 in your browser
3. Perform some predictions to see jobs in the Web UI

If tests failed:
1. Install PySpark: pip install pyspark
2. Re-run this test script
3. Check Java installation (required for Spark)
4. Ensure port 4040 is not blocked by firewall
    """)

def show_troubleshooting():
    print("\n" + "="*50)
    print("TROUBLESHOOTING TIPS")
    print("="*50)
    print("""
Common Issues:
✗ 'ModuleNotFoundError: No module named 'pyspark''
  Solution: pip install pyspark

✗ 'Java not found' or 'JAVA_HOME not set'
  Solution: Install Java and set JAVA_HOME environment variable

✗ 'Port 4040 already in use'
  Solution: Change port with .config("spark.ui.port", "4041")

✗ 'Web UI not accessible'
  Solution: Check firewall settings for port 4040
    """)

if __name__ == "__main__":
    print("PySpark Installation and Web UI Test\n")
    
    success = test_pyspark_installation()
    
    if success:
        print("\n🎉 All tests passed! PySpark is ready to use.")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")
    
    show_next_steps()
    show_troubleshooting()