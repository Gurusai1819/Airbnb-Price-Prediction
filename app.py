from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# Load the trained model and get expected feature order
try:
    model = joblib.load('models/airbnb_price_predictor_realistic.pkl')
    print("Model loaded successfully!")
    if hasattr(model, 'feature_names_in_'):
        expected_features = list(model.feature_names_in_)
        print("Model expects features in this order:", expected_features)
    else:
        expected_features = None
        print("Model doesn't have feature_names_in_ attribute")
except Exception as e:
    print(f"Model loading failed: {e}")
    model = None
    expected_features = None

@app.route('/api/health')
def health():
    return jsonify({"status": "healthy", "model_loaded": model is not None})

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from request
        data = request.get_json()

        # Extract features - match EXACTLY with model training
        features = {
            'accommodates': int(data.get('accommodates', 2)),
            'bedrooms': int(data.get('bedrooms', 1)),
            'bathrooms': int(data.get('bathrooms', 1)),
            'latitude': float(data.get('latitude', 40.7128)),
            'longitude': float(data.get('longitude', -74.0060))
        }

        # Add one-hot encoded features - MUST MATCH TRAINING EXACTLY
        cities = ['barcelona', 'berlin', 'london', 'los_angeles', 'new_york', 'paris', 'sydney', 'tokyo']
        room_types = ['Entire home/apt', 'Private room', 'Shared room']
        areas = ['Business District', 'Downtown', 'Historic Area', 'Suburb']

        city = data.get('city', 'new_york')
        room_type = data.get('room_type', 'Entire home/apt')
        area = data.get('neighbourhood', 'Downtown')  # Note: using 'area' naming from model

        # Add city features - exact match: city_barcelona, city_berlin, etc.
        for c in cities:
            features[f'city_{c}'] = 1 if c == city else 0

        # Add room type features - exact match: room_Entire home/apt, room_Private room, etc.
        for rt in room_types:
            features[f'room_{rt}'] = 1 if rt == room_type else 0

        # Add area features - exact match: area_Business District, area_Downtown, etc.
        for a in areas:
            features[f'area_{a}'] = 1 if a == area else 0

        # Convert to DataFrame with CORRECT COLUMN ORDER
        if expected_features:
            # Ensure the features are in the exact same order as during training
            ordered_features = {feature: features.get(feature, 0) for feature in expected_features}
            features_df = pd.DataFrame([ordered_features])
        else:
            features_df = pd.DataFrame([features])

        print("Features being sent:", list(features_df.columns))  # Debug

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
                    "area": area,
                    "accommodates": features['accommodates'],
                    "bedrooms": features['bedrooms'],
                    "bathrooms": features['bathrooms']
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
