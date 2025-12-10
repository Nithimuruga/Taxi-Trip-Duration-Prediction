# How to Fix Spark Web UI Issues

## Problem
The Spark Web UI is not showing tasks and jobs execution. This is likely because:

1. PySpark is not installed
2. Spark is not properly configured
3. The application is not connecting to Spark correctly

## Solution Steps

### 1. Install PySpark
First, install PySpark and related dependencies:

```bash
cd d:\project1
pip install -r requirements.txt
```

Or install individually:
```bash
pip install pyspark==3.5.0
pip install pandas==2.0.3
```

### 2. Verify Installation
Check if PySpark is properly installed:

```python
import pyspark
print("PySpark version:", pyspark.__version__)

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Test").getOrCreate()
print("Spark session created successfully")
spark.stop()
```

### 3. Start Spark with Web UI
When running Spark applications, the Web UI should automatically start on port 4040. To ensure it's working:

```python
from pyspark.sql import SparkSession

# Create Spark session with explicit UI configuration
spark = SparkSession.builder \
    .appName("TaxiTripPrediction") \
    .config("spark.ui.enabled", "true") \
    .config("spark.ui.port", "4040") \
    .config("spark.sql.adaptive.enabled", "true") \
    .getOrCreate()

# Your Spark code here...

# Don't forget to stop the session
# spark.stop()
```

### 4. Check Spark Web UI
After starting a Spark application:
1. Open your web browser
2. Navigate to http://localhost:4040
3. You should see the Spark Web UI with Jobs, Stages, Storage, etc.

### 5. For the Taxi Trip Prediction System
The current implementation uses mock data instead of real PySpark. To enable real Spark functionality:

1. Uncomment the PySpark code in `taxi_trip_training.py` and `taxi_trip_prediction.py`
2. Ensure datasets are in the correct format
3. Run the training script to create a real model
4. The prediction script will then use the real Spark model

### 6. Common Issues and Solutions

#### Issue: Port 4040 Already in Use
```bash
# Start Spark on a different port
spark-shell --conf "spark.ui.port=4041"
```

#### Issue: Web UI Not Accessible
Check if the firewall is blocking the port:
- Windows: Check Windows Defender Firewall settings
- Allow port 4040 (or your chosen port) for inbound connections

#### Issue: No Jobs Showing
Ensure your code actually triggers Spark actions:
```python
# This triggers a job
df.count()

# This doesn't (lazy evaluation)
df.filter(df.column > 5)
```

### 7. Testing Spark Connection
Create a simple test script:

```python
# test_spark.py
from pyspark.sql import SparkSession

def test_spark():
    try:
        # Create Spark session
        spark = SparkSession.builder \
            .appName("ConnectionTest") \
            .config("spark.ui.enabled", "true") \
            .config("spark.ui.port", "4040") \
            .getOrCreate()
        
        # Create a simple DataFrame
        data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
        columns = ["Name", "Age"]
        df = spark.createDataFrame(data, columns)
        
        # Trigger an action to create a job
        print("Row count:", df.count())
        df.show()
        
        print("Spark is working correctly!")
        print("Check http://localhost:4040 for the Web UI")
        
        # Keep the session alive for UI access
        input("Press Enter to stop Spark session...")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'spark' in locals():
            spark.stop()

if __name__ == "__main__":
    test_spark()
```

Run this script and check http://localhost:4040 to verify the Web UI is working.

## Notes
- The current implementation uses mock data for demonstration purposes
- To see real Spark jobs, you need to uncomment and use the actual PySpark code
- The Web UI will only show activity when actual Spark jobs are running