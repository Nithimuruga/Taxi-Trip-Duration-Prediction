# Using Uploaded Options Dataset for Predictions

This document explains how the Taxi Trip Duration Prediction System now uses the uploaded options dataset for making predictions.

## How It Works

### 1. Upload Your Options Dataset
- Navigate to the "Train Model" tab in the web interface
- Select the "Upload Options Data" tab
- Upload a CSV file containing location names and their coordinates

### 2. Dataset Format
Your options dataset must have the following columns:
- `place_name`: The name of the location
- `latitude`: The latitude coordinate
- `longitude`: The longitude coordinate

Example:
```csv
place_name,latitude,longitude
Downtown Office,40.7128,-74.0060
Airport Terminal,40.6413,-73.7781
Shopping Mall,40.7505,-73.9934
```

### 3. Making Predictions
- Go to the "Predict Duration" tab
- Enter pickup and drop-off location names that exactly match entries in your uploaded dataset
- Select the time of day
- Click "Predict Trip Duration"

### 4. System Behavior
- The system loads your uploaded options dataset
- Looks up the exact coordinates for your specified locations
- Calculates the distance using the Haversine formula
- Uses this distance for fare calculation and duration prediction

## Key Improvements

### No More Random Coordinates
Previously, if you entered a location not in the system's predefined list, it would generate random coordinates. This often resulted in unrealistic distances (like the 1739.55 km you encountered).

Now, the system:
- Only accepts locations that exist in your uploaded dataset
- Provides clear error messages for unknown locations
- Uses exact coordinates from your dataset for accurate calculations

### Full Flexibility
You can now:
- Use any set of locations you want
- Define your own coordinate system
- Update your location data anytime by uploading a new options dataset

## Error Handling

If you enter a location that doesn't exist in your uploaded options dataset, you'll receive a clear error message:
> "Pickup place 'X' not found in options dataset!"

This prevents the system from making predictions with incorrect or random data.

## Example Workflow

1. Create an options dataset with your locations:
   ```csv
   place_name,latitude,longitude
   Home,40.7128,-74.0060
   Work,40.7580,-73.9855
   ```

2. Upload this dataset through the web interface

3. Make a prediction:
   - Pickup: "Home"
   - Drop-off: "Work"
   - Time of Day: "Morning"

4. The system will:
   - Find "Home" in your dataset and get coordinates (40.7128, -74.0060)
   - Find "Work" in your dataset and get coordinates (40.7580, -73.9855)
   - Calculate the distance between these exact coordinates
   - Provide an accurate trip duration prediction

This approach ensures that all predictions are based on your actual location data rather than approximations or random values.