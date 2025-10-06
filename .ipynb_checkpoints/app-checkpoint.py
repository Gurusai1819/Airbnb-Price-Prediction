# Create a corrected version of app.py
@"
from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # Now it will look in templates folder

# Load the trained model
try:
    model = joblib.load('models/airbnb_price_predictor_realistic.pkl')
    print("Model loaded successfully!")
except Exception as e:
    print(f"Model loading failed: {e}")
    model = None

@app.route('/api/health')
def health():
    return jsonify({"status": "healthy", "model_loaded": model is not None})

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from request
        data = request.get_json()

        # Extract features
        city = data.get('city', 'new_york')
        room_type = data.get('room_type', 'Entire home/apt')
        neighbourhood = data.get('neighbourhood', 'Downtown')
        accommodates = int(data.get('accommodates', 2))
        bedrooms = int(data.get('bedrooms', 1))
        bathrooms = int(data.get('bathrooms', 1))
        latitude = float(data.get('latitude', 40.7128))
        longitude = float(data.get('longitude', -74.0060))

        # Create feature dictionary
        features = {
            'accommodates': accommodates,
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'latitude': latitude,
            'longitude': longitude
        }

        # Add one-hot encoded features
        cities = ['new_york', 'london', 'tokyo', 'paris', 'sydney', 'los_angeles', 'berlin', 'barcelona']
        room_types = ['Entire home/apt', 'Private room', 'Shared room']
        neighbourhoods = ['Downtown', 'Suburb', 'Business District', 'Historic Area']

        # Add city features
        for c in cities:
            features[f'city_{c}'] = 1 if c == city else 0

        # Add room type features
        for rt in room_types:
            features[f'room_{rt}'] = 1 if rt == room_type else 0

        # Add neighbourhood features
        for nb in neighbourhoods:
            features[f'area_{nb}'] = 1 if nb == neighbourhood else 0

        # Convert to DataFrame
        features_df = pd.DataFrame([features])

        # Make prediction
        if model:
            predicted_price = model.predict(features_df)[0]
            confidence = "high" if abs(predicted_price - 150) < 50 else "medium"

            return jsonify({
                "success": True,
                "predicted_price": round(float(predicted_price), 2),
                "currency": "USD",
                "confidence": confidence,
                "input_features": {
                    "city": city,
                    "room_type": room_type,
                    "neighbourhood": neighbourhood,
                    "accommodates": accommodates,
                    "bedrooms": bedrooms,
                    "bathrooms": bathrooms
                }
            })
        else:
            return jsonify({
                "success": False,
                "error": "Model not loaded"
            }), 500

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400

if __name__ == '__main__':
    print("Starting Airbnb Price Prediction App...")
    app.run(debug=True, host='0.0.0.0', port=5000)
"@ | Set-Content app.py