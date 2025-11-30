"""Python script for making predictions - called by Next.js API."""
import sys
import json
import joblib
import pandas as pd
from pathlib import Path

def predict(input_data):
    """Make churn prediction."""
    # Load model
    project_root = Path(__file__).parent.parent
    model_path = project_root / "artifacts" / "churn_model.pkl"
    
    if not model_path.exists():
        return {
            "error": "Model not found. Please train the model first."
        }
    
    try:
        model = joblib.load(model_path)
        
        # Convert input to DataFrame
        df = pd.DataFrame([input_data])
        
        # Make prediction
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0]
        
        return {
            "prediction": int(prediction),
            "probability": float(probability[1]),
            "confidence": float(max(probability)),
            "success": True
        }
    except Exception as e:
        return {
            "error": str(e),
            "success": False
        }

if __name__ == "__main__":
    # Read input from command line
    input_json = sys.argv[1] if len(sys.argv) > 1 else "{}"
    input_data = json.loads(input_json)
    
    # Make prediction
    result = predict(input_data)
    
    # Output JSON
    print(json.dumps(result))



