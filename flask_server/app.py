# flask_server/app.py

from flask import Flask, request, jsonify
import joblib
import os
from urllib.parse import urlparse

# Safe path loading
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Move up 1 folder
MODEL_PATH = os.path.join(BASE_DIR, 'model_training', 'phishing_detector.pkl')

# Initialize Flask app
app = Flask(__name__)

# Load trained model
model = joblib.load(MODEL_PATH)

# Feature extraction (must match training)
def extract_features(url):
    features = []
    features.append(len(url))
    features.append(int(url.startswith('https')))
    features.append(url.count('.'))
    features.append(url.count('-'))
    features.append(url.count('@'))
    features.append(url.count('=') + url.count('&'))
    return features

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    if 'url' not in data:
        return jsonify({'error': 'Missing URL'}), 400

    url = data['url']
    features = [extract_features(url)]
    prediction = model.predict(features)[0]

    return jsonify({
        'url': url,
        'is_phishing': bool(prediction)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
