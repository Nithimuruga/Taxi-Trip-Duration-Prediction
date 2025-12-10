#!/usr/bin/env python3
"""
Flask web application for Taxi Trip Duration Prediction System
"""

import os
import math
import random
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import pandas as pd
import pickle
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MODEL_FOLDER'] = 'models'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Ensure upload and model directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['MODEL_FOLDER'], exist_ok=True)

def train_model_from_train_data():
    """Train model using the train_data.csv file"""
    try:
        # Path to train_data.csv file
        train_data_path = os.path.join(app.root_path, 'train_data.csv')
        
        # Check if train_data.csv exists
        if not os.path.exists(train_data_path):
            return False, "train_data.csv file not found"
        
        # Load the training data
        df = pd.read_csv(train_data_path)
        
        # Check if transport_medium column exists
        if 'transport_medium' in df.columns:
            # Encode transport_medium
            transport_mapping = {'car': 0, 'bike': 1}
            df['transport_encoded'] = df['transport_medium'].map(transport_mapping)
        else:
            # If no transport column, default to car (0)
            df['transport_encoded'] = 0
        
        # Encode time_of_day
        time_mapping = {'Morning': 0, 'Afternoon': 1, 'Evening': 2, 'Night': 3}
        df['time_of_day_encoded'] = df['time_of_day'].map(time_mapping)
        
        # Prepare feature matrix X and target vector y
        # Features: distance_km, time_of_day_encoded, transport_encoded
        X = df[['distance_km', 'time_of_day_encoded', 'transport_encoded']].values
        y = df['trip_duration_minutes'].values
        
        # Create and train the model
        model = LinearRegression()
        model.fit(X, y)
        
        # Save the trained model
        model_path = os.path.join(app.config['MODEL_FOLDER'], 'fixed_taxi_trip_model.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(model, f)
        
        return True, "Model trained successfully with transport medium"
    except Exception as e:
        return False, str(e)

# Initialize the model when the app starts
def initialize_model():
    model_path = os.path.join(app.config['MODEL_FOLDER'], 'fixed_taxi_trip_model.pkl')
    if not os.path.exists(model_path):
        # Train model from train_data.csv if it exists
        success, message = train_model_from_train_data()
        if success:
            print(f"Model initialized: {message}")
        else:
            print(f"Failed to initialize model: {message}")
            # Create a simple fallback model
            model = LinearRegression()
            X_sample = np.array([[5.0, 0, 0], [10.0, 1, 0], [15.0, 2, 0], [20.0, 3, 0]])  # distance, time_of_day_encoded, transport_encoded
            y_sample = np.array([15, 25, 35, 45])  # trip duration in minutes
            model.fit(X_sample, y_sample)
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)
            print("Fallback model created and saved.")

# Initialize the model when the app starts
initialize_model()

@app.route('/')
def index():
    return render_template('welcome.html')

@app.route('/predictor')
def predictor():
    return render_template('index.html')

@app.route('/train_model', methods=['POST'])
def train_model_endpoint():
    """Endpoint to train the model using train_data.csv"""
    try:
        success, message = train_model_from_train_data()
        if success:
            return jsonify({
                'status': 'success',
                'message': message
            })
        else:
            return jsonify({
                'status': 'error',
                'message': message
            })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        })

@app.route('/get_locations')
def get_locations():
    """Endpoint to fetch location options from the train_data.csv file"""
    try:
        # Path to train_data.csv file
        train_data_path = os.path.join(app.root_path, 'train_data.csv')
        
        # Check if train_data.csv exists
        if not os.path.exists(train_data_path):
            return jsonify({
                'status': 'error',
                'message': 'train_data.csv file not found!'
            })
        
        # Load the training data
        df = pd.read_csv(train_data_path)
        
        # Extract unique place names from both pickup and drop columns
        pickup_places = df['pickup_location'].unique().tolist()
        drop_places = df['drop_location'].unique().tolist()
        
        # Combine and deduplicate
        all_places = list(set(pickup_places + drop_places))
        
        return jsonify({
            'status': 'success',
            'locations': all_places
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        })

@app.route('/predict', methods=['POST'])
def predict():
    pickup_place = request.form['pickup_place']
    drop_place = request.form['drop_place']
    time_of_day = request.form['time_of_day']
    mode_of_taxi = request.form.get('mode_of_taxi', 'Car')  # Default to Car if not provided
    
    # Validate that pickup and drop-off locations are different
    if pickup_place == drop_place:
        return jsonify({
            'status': 'error',
            'message': 'Pickup and drop-off locations cannot be the same. Please select different locations.'
        })
    
    # Use fixed model
    model_path = os.path.join(app.config['MODEL_FOLDER'], 'fixed_taxi_trip_model.pkl')
    
    # Make prediction
    try:
        # Path to train_data.csv file
        train_data_path = os.path.join(app.root_path, 'train_data.csv')
        
        # Check if train_data.csv exists
        if not os.path.exists(train_data_path):
            return jsonify({
                'status': 'error',
                'message': 'train_data.csv file not found!'
            })
        
        # Load the training data to get distance
        df = pd.read_csv(train_data_path)
        
        # Find a row with matching pickup and drop places to get distance
        matching_rows = df[(df['pickup_location'] == pickup_place) & (df['drop_location'] == drop_place)]
        
        # Get distance from dataset or calculate it
        if not matching_rows.empty:
            # Use the distance from the first matching row
            distance = float(matching_rows.iloc[0]['distance_km'])
        else:
            # If no exact match, try to find any row with either pickup or drop location
            # and use a default distance (in a real implementation, you might want to 
            # calculate this differently)
            distance = 5.0  # Default distance in km
        
        # Use fixed model for prediction
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        
        # Encode time of day
        time_mapping = {'Morning': 0, 'Afternoon': 1, 'Evening': 2, 'Night': 3}
        time_encoded = time_mapping.get(time_of_day, 0)
        
        # Encode mode of taxi (convert UI values to dataset values)
        transport_mapping = {'Car': 0, 'Bike': 1}
        transport_encoded = transport_mapping.get(mode_of_taxi, 0)
        
        # Prepare features for prediction
        features = np.array([[distance, time_encoded, transport_encoded]])
        
        # Predict duration
        predicted_duration = model.predict(features)[0]
        
        # Find actual duration from the dataset if available
        actual_duration = None
        if not matching_rows.empty:
            actual_duration = float(matching_rows.iloc[0]['trip_duration_minutes'])
        
        # Apply traffic patterns based on time of day
        # Morning and Evening are peak traffic times - increase duration
        # Night is free traffic - decrease duration
        # Afternoon is moderate - slight variation
        traffic_multipliers = {
            'Morning': 1.3,   # 30% increase for peak morning traffic
            'Afternoon': 1.0, # No change for moderate traffic
            'Evening': 1.4,   # 40% increase for peak evening traffic
            'Night': 0.8      # 20% decrease for free night traffic
        }
        
        # Apply traffic multiplier to predicted duration
        traffic_adjusted_duration = predicted_duration * traffic_multipliers.get(time_of_day, 1.0)
        
        # Remove randomness for consistent results
        final_predicted_duration = traffic_adjusted_duration
        
        # Calculate fare details with very low base fare
        base_fare = 10.00  # Very low base fare in INR        
        # Adjust fare based on mode of taxi with very low rates
        if mode_of_taxi == 'Bike':
            base_fare *= 0.7  # 30% discount for bikes
            distance_cost = distance * 2.00  # Very low rate for bikes
        else:
            distance_cost = distance * 3.00  # Very low rate per kilometer for cars
            
        time_multiplier = {'Morning': 1.2, 'Afternoon': 1.0, 'Evening': 1.3, 'Night': 0.9}
        time_premium = 20.00 * (time_multiplier.get(time_of_day, 1.0) - 1.0)  # Time premium in INR
        subtotal = base_fare + distance_cost + time_premium
        tax = subtotal * 0.05  # 5% GST
        total_fare = subtotal + tax
        
        # Use dummy coordinates since they're not in the dataset
        pickup_lat = 10.9601
        pickup_lon = 78.0766
        drop_lat = 10.9608
        drop_lon = 78.0802
        pickup_coords = (pickup_lat, pickup_lon)
        drop_coords = (drop_lat, drop_lon)
        
        # Determine direction (simplified)
        if pickup_lat < drop_lat and pickup_lon < drop_lon:
            direction = "Northeast"
        elif pickup_lat < drop_lat and pickup_lon > drop_lon:
            direction = "Northwest"
        elif pickup_lat > drop_lat and pickup_lon < drop_lon:
            direction = "Southeast"
        else:
            direction = "Southwest"
            
        # Determine delay reasons and suggestions based on various factors
        delay_reasons = []
        suggestions = []
        
        # Time of day based delays
        if time_of_day == "Morning" or time_of_day == "Evening":
            delay_reasons.append("Peak traffic hours")
            suggestions.append("Consider traveling during off-peak hours (Afternoon/Night) for faster trips")
        elif time_of_day == "Night":
            delay_reasons.append("Limited traffic but potentially slower driving")
            suggestions.append("Night travel is safer but may take slightly longer due to cautious driving")
            
        # Distance based delays
        if distance > 20:
            delay_reasons.append("Long distance route")
            suggestions.append("Long distance trips naturally take more time")
        elif distance < 5:
            delay_reasons.append("Short distance with potential local traffic")
            suggestions.append("Short trips can sometimes take longer due to local traffic congestion")
            
        # Mode of transport based suggestions
        if mode_of_taxi == "Bike":
            delay_reasons.append("Bike speed limitations")
            suggestions.append("Bikes are economical but slower; consider car for urgent trips")
        else:
            suggestions.append("Cars offer faster travel compared to bikes")
            
        # Generic suggestions based on traffic patterns
        suggestions.append("Check real-time traffic updates before starting your journey")
        suggestions.append("Plan alternate routes to avoid known traffic bottlenecks")
        
        result = {
            'status': 'success',
            'duration': round(final_predicted_duration, 2),
            'duration_hours': round(final_predicted_duration / 60, 2),  # Duration in hours
            'pickup_coords': pickup_coords,
            'drop_coords': drop_coords,
            'time_of_day': time_of_day,
            'mode_of_taxi': mode_of_taxi,
            'distance_km': round(distance, 2),
            'fare_estimate': {
                'base_fare': round(base_fare, 2),
                'distance_cost': round(distance_cost, 2),
                'time_premium': round(time_premium, 2),
                'tax': round(tax, 2),
                'total_fare': round(total_fare, 2)
            },
            'route_info': {
                'direction': direction,
                'estimated_stops': 0 if distance < 2 else min(5, int(distance / 2)),
                'traffic_factor': 1.0  # Fixed value instead of random
            },
            'delay_analysis': {
                'reasons': delay_reasons,
                'suggestions': suggestions
            }
        }
        
        # Add actual duration if available
        if actual_duration is not None:
            result['actual_duration'] = round(actual_duration, 2)
            result['duration_comparison'] = {
                'predicted': round(final_predicted_duration, 2),
                'actual': round(actual_duration, 2),
                'difference': round(abs(final_predicted_duration - actual_duration), 2)
            }
            
            # Add comparison-based delay analysis
            difference = abs(final_predicted_duration - actual_duration)
            if difference > 10:  # If difference is more than 10 minutes
                if actual_duration > final_predicted_duration:
                    result['delay_analysis']['reasons'].append("Unexpected traffic or road conditions")
                    result['delay_analysis']['suggestions'].append("Check for road closures or accidents before traveling")
                else:
                    result['delay_analysis']['reasons'].append("Faster than expected travel")
                    result['delay_analysis']['suggestions'].append("Ideal conditions encountered, good time for travel")
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)