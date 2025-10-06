# Airbnb Price Prediction - Multi-City Analysis

A machine learning project that predicts Airbnb listing prices across 8 major cities.

## Features
- Multi-city analysis (NYC, London, Tokyo, Paris, etc.)
- Random Forest machine learning model
- Flask web application
- REST API

## Installation
1. pip install -r requirements.txt
2. python app.py
3. Visit http://localhost:5000

## API
POST /api/predict
{
    "city": "new_york",
    "room_type": "Entire home/apt",
    "neighbourhood": "Downtown",
    "accommodates": 2
}