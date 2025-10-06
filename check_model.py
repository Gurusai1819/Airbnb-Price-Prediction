import joblib
import pandas as pd

try:
    model = joblib.load('models/airbnb_price_predictor_realistic.pkl')
    print("Model type:", type(model))
    print("Model loaded successfully!")
    
    # Check if model has feature names attribute
    if hasattr(model, 'feature_names_in_'):
        print("Model features:", list(model.feature_names_in_))
    else:
        print("Model doesn't have feature_names_in_ attribute")
        
    # Check if it's a pipeline
    if hasattr(model, 'steps'):
        print("This is a pipeline with steps:", [name for name, step in model.steps])
        
    # Try to get feature names from the final estimator
    if hasattr(model, 'named_steps') and 'classifier' in model.named_steps:
        final_estimator = model.named_steps['classifier']
        if hasattr(final_estimator, 'feature_names_in_'):
            print("Final estimator features:", list(final_estimator.feature_names_in_))
            
except Exception as e:
    print(f"Error: {e}")
