from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.ml.feature import StringIndexer, OneHotEncoder, VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml import Pipeline
from pyspark.sql.types import DoubleType
import sys

def train_model(training_data_path, model_save_path):
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("TaxiTripDurationPrediction") \
        .getOrCreate()
    
    # Load training data
    df = spark.read.option("header", "true").csv(training_data_path)
    
    # Convert columns to appropriate types
    df = df.withColumn("distance_km", col("distance_km").cast(DoubleType()))
    df = df.withColumn("pickup_latitude", col("pickup_latitude").cast(DoubleType()))
    df = df.withColumn("pickup_longitude", col("pickup_longitude").cast(DoubleType()))
    df = df.withColumn("drop_latitude", col("drop_latitude").cast(DoubleType()))
    df = df.withColumn("drop_longitude", col("drop_longitude").cast(DoubleType()))
    df = df.withColumn("trip_duration_minutes", col("trip_duration_minutes").cast(DoubleType()))
    
    # Feature engineering for time_of_day
    indexer = StringIndexer(inputCol="time_of_day", outputCol="time_of_day_index")
    encoder = OneHotEncoder(inputCol="time_of_day_index", outputCol="time_of_day_encoded")
    
    # Assemble features
    assembler = VectorAssembler(
        inputCols=["distance_km", "time_of_day_encoded"],
        outputCol="features"
    )
    
    # Define the linear regression model
    lr = LinearRegression(featuresCol="features", labelCol="trip_duration_minutes")
    
    # Create pipeline
    pipeline = Pipeline(stages=[indexer, encoder, assembler, lr])
    
    # Train the model
    model = pipeline.fit(df)
    
    # Save the model
    model.write().overwrite().save(model_save_path)
    
    print(f"Model trained and saved to {model_save_path}")
    
    # Stop Spark session
    spark.stop()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: taxi_trip_training.py <training_data_path> <model_save_path>")
        sys.exit(1)
    
    training_data_path = sys.argv[1]
    model_save_path = sys.argv[2]
    
    train_model(training_data_path, model_save_path)