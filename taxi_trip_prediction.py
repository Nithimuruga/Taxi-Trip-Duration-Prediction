from pyspark.sql import SparkSession
from pyspark.sql.functions import col, radians, sin, cos, atan2, sqrt
from pyspark.sql.types import DoubleType, StructType, StructField, StringType
from pyspark.ml.pipeline import PipelineModel
import sys

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees)
    """
    # Convert decimal degrees to radians 
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a)) 
    r = 6371  # Radius of earth in kilometers
    return c * r

def create_haversine_udf():
    """Create a UDF for calculating haversine distance"""
    from pyspark.sql.functions import udf
    from pyspark.sql.types import DoubleType
    
    return udf(haversine_distance, DoubleType())

def predict_duration(model_path, options_data_path, pickup_place, drop_place, time_of_day):
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("TaxiTripDurationPrediction") \
        .getOrCreate()
    
    # Register the haversine UDF
    haversine_udf = create_haversine_udf()
    spark.udf.register("haversine_distance", haversine_udf)
    
    # Load the trained model
    model = PipelineModel.load(model_path)
    
    # Load options dataset (lookup table)
    options_df = spark.read.option("header", "true").csv(options_data_path)
    
    # Cache the options dataset for faster lookups
    options_df.cache()
    
    # Get coordinates for pickup place
    pickup_coords = options_df.filter(col("place_name") == pickup_place).select("latitude", "longitude").collect()
    if not pickup_coords:
        raise ValueError(f"Pickup place '{pickup_place}' not found in options dataset")
    
    pickup_lat = float(pickup_coords[0]["latitude"])
    pickup_lon = float(pickup_coords[0]["longitude"])
    
    # Get coordinates for drop place
    drop_coords = options_df.filter(col("place_name") == drop_place).select("latitude", "longitude").collect()
    if not drop_coords:
        raise ValueError(f"Drop place '{drop_place}' not found in options dataset")
    
    drop_lat = float(drop_coords[0]["latitude"])
    drop_lon = float(drop_coords[0]["longitude"])
    
    # Calculate distance using Haversine formula
    distance = haversine_distance(pickup_lat, pickup_lon, drop_lat, drop_lon)
    
    # Create a DataFrame with the input data for prediction
    schema = StructType([
        StructField("distance_km", DoubleType(), True),
        StructField("time_of_day", StringType(), True)
    ])
    
    prediction_data = [(distance, time_of_day)]
    prediction_df = spark.createDataFrame(prediction_data, schema)
    
    # Make prediction
    result = model.transform(prediction_df)
    
    # Extract predicted duration
    predicted_duration = result.select("prediction").collect()[0]["prediction"]
    
    # Stop Spark session
    spark.stop()
    
    return predicted_duration, pickup_lat, pickup_lon, drop_lat, drop_lon

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: taxi_trip_prediction.py <model_path> <options_data_path> <pickup_place> <drop_place> <time_of_day>")
        sys.exit(1)
    
    model_path = sys.argv[1]
    options_data_path = sys.argv[2]
    pickup_place = sys.argv[3]
    drop_place = sys.argv[4]
    time_of_day = sys.argv[5]
    
    try:
        duration, pickup_lat, pickup_lon, drop_lat, drop_lon = predict_duration(
            model_path, options_data_path, pickup_place, drop_place, time_of_day)
        
        print(f"Predicted trip duration: {duration:.2f} minutes")
        print(f"Pickup coordinates: ({pickup_lat}, {pickup_lon})")
        print(f"Drop coordinates: ({drop_lat}, {drop_lon})")
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)