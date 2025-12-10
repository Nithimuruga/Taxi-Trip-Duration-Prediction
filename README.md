# Taxi Trip Duration Prediction System

This system predicts taxi trip durations using machine learning with a fixed pre-trained model approach for flexible and accurate predictions. The system features an innovative UI frontend with detailed prediction results for an enhanced user experience.

## Features

- **Fixed Pre-trained Model**: Uses scikit-learn LinearRegression model that is pre-trained and fixed in the backend
- **Haversine Distance Calculation**: Accurate geospatial distance computation
- **Single Dataset Design**: 
  - Options Dataset: For location coordinate lookup during prediction
- **Innovative Web UI**: Modern Flask-based interface with tabbed navigation and responsive design
- **Real-time Predictions**: Instant duration predictions with detailed results
- **No Training Required**: Model is fixed in backend, no need to upload training data

## System Architecture

```
┌─────────────────────┐    ┌──────────────────┐
│  Fixed ML Model     │───▶│  Prediction      │
│ (Pre-trained)       │    │  Engine          │
└─────────────────────┘    └──────────────────┘
                                   │
┌─────────────────────┐            ▼
│  Options Dataset    │───▶  Coordinate Lookup
│ (Place Locations)   │          
└─────────────────────┘          
                          ┌─────────────┐
                          │ Web UI with │
                          │ Results     │
                          └─────────────┘
```

## UI Features

- **Tabbed Interface**: Organized navigation between Home, Prediction, and Spark Web UI sections
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive Forms**: Easy dataset uploading and prediction input
- **Visual Feedback**: Real-time results with detailed breakdown
- **Modern Styling**: Gradient backgrounds, card-based layout, and smooth animations

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your browser to `http://localhost:5000`

3. Explore the interface:
   - Upload your options dataset in the Home section
   - Make predictions in the "Predict Duration" section
   - View detailed results with fare breakdown

## Dataset Formats

### Options Dataset Columns
- `place_name`: Name of location
- `latitude`: Latitude coordinate
- `longitude`: Longitude coordinate

## Technical Implementation

### ML Model
Uses a pre-trained scikit-learn LinearRegression model with:
- Features: Distance (km), Time of day (encoded)
- Target: Trip duration (minutes)

### Haversine Formula
Calculates the great-circle distance between two points on Earth:
```
a = sin²(Δφ/2) + cos φ1 ⋅ cos φ2 ⋅ sin²(Δλ/2)
c = 2 ⋅ atan2( √a, √(1−a) )
d = R ⋅ c
```
Where φ is latitude, λ is longitude, R is Earth's radius (6371 km)

### Fare Calculation
Implements a realistic fare calculation model:
- Base fare: ₹150.00
- Distance cost: ₹12.00 per kilometer
- Time premium: Multiplier based on time of day
- Tax: 5% GST on subtotal

### UI Technologies
- **Flask**: Backend web framework
- **Bootstrap 5**: Responsive frontend framework
- **jQuery**: DOM manipulation and AJAX requests
- **HTML5/CSS3**: Modern markup and styling

### Error Handling
- Proper validation for missing datasets
- AJAX error handling with user-friendly messages
- Detailed logging for debugging purposes

## Files in This Repository

- `app.py`: Flask web application with fixed model implementation
- `templates/`: HTML templates for the web UI
- `sample_options_data.csv`: Example options dataset
- `requirements.txt`: Python package dependencies

## Spark Web UI

To monitor Spark jobs (if Spark is installed):
1. During prediction, Spark can start a web UI
2. Access it at `http://localhost:4040` (or next available port)
3. View job stages, tasks, and performance metrics

*Note: This feature requires PySpark to be properly installed and functioning.*