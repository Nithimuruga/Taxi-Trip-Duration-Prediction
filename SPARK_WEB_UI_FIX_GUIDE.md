# Comprehensive Guide to Fix Spark Web UI Issues

## Current Situation
The Spark Web UI is not showing tasks and jobs execution because PySpark is not installed on your system.

## Immediate Solutions

### Option 1: Quick Installation (Recommended)
Try installing PySpark with these commands in order:

```cmd
cd d:\project1

# First, try installing a specific version that's known to work well
pip install pyspark==3.4.1

# If that fails, try forcing reinstall of dependencies
pip install --force-reinstall --no-deps py4j==0.10.9.7

# Then try installing PySpark again
pip install pyspark==3.4.1
```

### Option 2: Alternative Installation Methods

#### Method A: Using Conda (if you have Anaconda/Miniconda)
```cmd
conda install pyspark=3.4.1
```

#### Method B: Install from Wheel (faster)
```cmd
pip install --only-binary=all pyspark==3.4.1
```

#### Method C: User Installation (if you have permission issues)
```cmd
pip install --user pyspark==3.4.1
```

## Configuration Changes Needed

### 1. Update app.py for Real Spark Integration
Currently, the application uses mock data. To enable real Spark functionality:

In `app.py`, uncomment and modify the PySpark sections:

```python
# At the top of app.py, add:
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import StringIndexer, OneHotEncoder, VectorAssembler
from pyspark.ml.regression import LinearRegression
import pyspark.sql.functions as F
from pyspark.sql.types import *

# In the training section, replace mock training with real PySpark:
def train_model_with_spark(training_file_path):
    # Create Spark session with Web UI enabled
    spark = SparkSession.builder \
        .appName("TaxiTripDurationPrediction") \
        .config("spark.ui.enabled", "true") \
        .config("spark.ui.port", "4040") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()
    
    try:
        # Load training data
        training_df = spark.read.option("header", "true").csv(training_file_path)
        
        # Define feature transformation pipeline
        pickup_indexer = StringIndexer(inputCol="pickup_place_name", outputCol="pickup_place_indexed")
        drop_indexer = StringIndexer(inputCol="drop_place_name", outputCol="drop_place_indexed")
        encoder = OneHotEncoder(inputCols=["pickup_place_indexed", "drop_place_indexed"],
                               outputCols=["pickup_place_encoded", "drop_place_encoded"])
        assembler = VectorAssembler(inputCols=["pickup_place_encoded", "drop_place_encoded", 
                                             "distance_km", "time_of_day_indexed"],
                                  outputCol="features")
        lr = LinearRegression(featuresCol="features", labelCol="trip_duration_minutes")
        
        pipeline = Pipeline(stages=[pickup_indexer, drop_indexer, encoder, assembler, lr])
        
        # Train model (this will show in Web UI)
        model = pipeline.fit(training_df)
        
        # Save model
        model.write().overwrite().save("models/trip_duration_model")
        
        return True
    finally:
        spark.stop()

# In the prediction section, replace mock prediction with real PySpark:
def predict_with_spark(pickup_place, drop_place, time_of_day):
    # Create Spark session
    spark = SparkSession.builder \
        .appName("TaxiTripDurationPrediction") \
        .config("spark.ui.enabled", "true") \
        .config("spark.ui.port", "4040") \
        .getOrCreate()
    
    try:
        # Load model
        from pyspark.ml import PipelineModel
        model = PipelineModel.load("models/trip_duration_model")
        
        # Create input DataFrame
        input_data = [(pickup_place, drop_place, 0.0, time_of_day)]  # distance will be calculated
        input_columns = ["pickup_place_name", "drop_place_name", "distance_km", "time_of_day"]
        input_df = spark.createDataFrame(input_data, input_columns)
        
        # Apply prediction (this will show in Web UI)
        predictions = model.transform(input_df)
        result = predictions.select("prediction").collect()[0]["prediction"]
        
        return result
    finally:
        spark.stop()
```

### 2. Enable Real Haversine Calculation in PySpark UDF

```python
# Add this to app.py for real distance calculation:
from pyspark.sql.functions import udf
from pyspark.sql.types import DoubleType
import math

@udf(returnType=DoubleType())
def haversine_distance_udf(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees)
    """
    # Convert decimal degrees to radians 
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a)) 
    r = 6371 # Radius of earth in kilometers
    return c * r

# Register the UDF
spark.udf.register("haversine_distance", haversine_distance_udf)
```

## Troubleshooting Spark Web UI

### 1. Check if Spark is Running
```cmd
# Look for Spark processes
tasklist | findstr java
```

### 2. Verify Port Availability
```cmd
# Check if port 4040 is in use
netstat -an | findstr 4040
```

### 3. Firewall Settings
- Open Windows Defender Firewall
- Allow port 4040 for inbound connections
- Or temporarily disable firewall for testing

### 4. Browser Access
- Open browser and go to: http://localhost:4040
- If that doesn't work, try: http://127.0.0.1:4040
- If port is busy, try: http://localhost:4041

## Testing Spark Installation

Create a simple test file `spark_test.py`:

```python
from pyspark.sql import SparkSession

# Create Spark session with Web UI
spark = SparkSession.builder \
    .appName("WebUITest") \
    .config("spark.ui.enabled", "true") \
    .config("spark.ui.port", "4040") \
    .getOrCreate()

print("Spark Web UI should be available at http://localhost:4040")

# Create test data
data = [("Alice", 25), ("Bob", 30), ("Charlie", 35)]
columns = ["Name", "Age"]
df = spark.createDataFrame(data, columns)

# Trigger job to appear in Web UI
print("Row count:", df.count())

# Keep session alive
input("Press Enter to stop Spark...")

spark.stop()
```

Run with:
```cmd
cd d:\project1
python spark_test.py
```

Then check http://localhost:4040

## Common Issues and Solutions

### Issue 1: "No module named 'pyspark'"
**Solution:** Install PySpark
```cmd
pip install pyspark==3.4.1
```

### Issue 2: "Java not found"
**Solution:** Install Java and set JAVA_HOME
1. Download and install Java JDK 8 or 11
2. Set JAVA_HOME environment variable

### Issue 3: "Port already in use"
**Solution:** Change port
```python
.config("spark.ui.port", "4041")
```

### Issue 4: "Web UI not showing jobs"
**Solution:** Ensure you're triggering Spark actions
```python
# This triggers a job (shows in UI):
df.count()

# This doesn't (lazy evaluation):
df.filter(df.Age > 30)
```

## Performance Tips

### 1. Optimize Spark Configuration
```python
spark = SparkSession.builder \
    .appName("TaxiTripPrediction") \
    .config("spark.ui.enabled", "true") \
    .config("spark.ui.port", "4040") \
    .config("spark.sql.adaptive.enabled", "true") \
    .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
    .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
    .getOrCreate()
```

### 2. Cache Frequently Used DataFrames
```python
# Cache options dataset for faster lookups
options_df.cache()
```

## Next Steps

1. Successfully install PySpark using one of the methods above
2. Modify `app.py` to use real PySpark instead of mock data
3. Run the application and check http://localhost:4040
4. Perform some predictions to see jobs appearing in the Web UI

## Support Resources

- PySpark Documentation: https://spark.apache.org/docs/latest/api/python/
- Spark Web UI Guide: https://spark.apache.org/docs/latest/web-ui.html
- PySpark Installation Guide: https://spark.apache.org/docs/latest/api/python/getting_started/install.html