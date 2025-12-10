#!/usr/bin/env python3
"""
Script to process data through Spark Web UI
"""

import os
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, IntegerType
import pandas as pd

def create_spark_session():
    """Create Spark session with Web UI enabled"""
    spark = SparkSession.builder \
        .appName("TaxiTripDataProcessing") \
        .config("spark.ui.enabled", "true") \
        .config("spark.ui.port", "4040") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()
    
    print("Spark Web UI is available at: http://localhost:4040")
    return spark

def load_and_process_data(spark):
    """Load and process taxi trip data using Spark"""
    # Define schema for the data
    schema = StructType([
        StructField("pickup_location", StringType(), True),
        StructField("drop_location", StringType(), True),
        StructField("distance_km", DoubleType(), True),
        StructField("time_of_day", StringType(), True),
        StructField("trip_duration_minutes", DoubleType(), True),
        StructField("transport_medium", StringType(), True)
    ])
    
    # Path to train_data.csv
    train_data_path = os.path.join(os.getcwd(), "train_data.csv")
    
    # Check if file exists
    if not os.path.exists(train_data_path):
        print("train_data.csv not found. Creating sample data...")
        # Create sample data
        sample_data = [
            ("Location_A", "Location_B", 5.2, "Morning", 15.5, "car"),
            ("Location_B", "Location_C", 8.7, "Afternoon", 22.3, "bike"),
            ("Location_C", "Location_D", 12.1, "Evening", 35.7, "car"),
            ("Location_D", "Location_E", 3.4, "Night", 12.8, "bike"),
            ("Location_E", "Location_F", 15.6, "Morning", 42.1, "car")
        ]
        
        # Create DataFrame
        df = spark.createDataFrame(sample_data, schema)
    else:
        # Load data from CSV
        print(f"Loading data from {train_data_path}")
        df = spark.read.option("header", "true").schema(schema).csv(train_data_path)
    
    # Show data info
    print("\nDataset Info:")
    print(f"Total records: {df.count()}")
    df.printSchema()
    
    # Show sample data
    print("\nSample Data:")
    df.show(5)
    
    # Perform some transformations to create Spark jobs
    print("\nPerforming data transformations...")
    
    # 1. Calculate average trip duration by time of day
    avg_duration_by_time = df.groupBy("time_of_day").avg("trip_duration_minutes")
    print("\nAverage trip duration by time of day:")
    avg_duration_by_time.show()
    
    # 2. Calculate average distance by transport medium
    avg_distance_by_transport = df.groupBy("transport_medium").avg("distance_km")
    print("\nAverage distance by transport medium:")
    avg_distance_by_transport.show()
    
    # 3. Filter trips longer than 30 minutes
    long_trips = df.filter(df.trip_duration_minutes > 30)
    print(f"\nNumber of trips longer than 30 minutes: {long_trips.count()}")
    long_trips.show()
    
    # 4. Add a new column for speed (km/h)
    df_with_speed = df.withColumn("speed_kmh", df.distance_km / (df.trip_duration_minutes / 60))
    print("\nTrips with calculated speed:")
    df_with_speed.select("pickup_location", "drop_location", "speed_kmh").show()
    
    return df

def main():
    """Main function to process data through Spark Web UI"""
    print("Starting Spark data processing...")
    print("Using PySpark version:", SparkSession.builder.getOrCreate().version)
    
    # Create Spark session
    spark = create_spark_session()
    
    try:
        # Load and process data
        df = load_and_process_data(spark)
        
        # Keep the session alive so we can view the Web UI
        print("\nData processing completed!")
        print("Spark Web UI is now active with job information.")
        print("Navigate to http://localhost:4040 to view the Spark Web UI.")
        print("Press Ctrl+C to stop the Spark session.")
        
        # Keep the program running to maintain the Web UI
        input("\nPress Enter to stop Spark session...")
        
    except KeyboardInterrupt:
        print("\nStopping Spark session...")
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        spark.stop()
        print("Spark session stopped.")

if __name__ == "__main__":
    main()