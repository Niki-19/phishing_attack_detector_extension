# model_training/train_phishing_detector.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Load dataset
dataset_path = os.path.join('phishing_dataset', 'urldata.csv')
data = pd.read_csv(dataset_path)

# Encode labels: 'bad' -> 1 (phishing), 'good' -> 0 (safe)
data['label'] = data['label'].apply(lambda x: 1 if x.strip().lower() == 'bad' else 0)

# Create new features
data['url_length'] = data['url'].apply(lambda x: len(x))
data['has_https'] = data['url'].apply(lambda x: 1 if 'https' in x else 0)
data['dot_count'] = data['url'].apply(lambda x: x.count('.'))
data['hyphen_count'] = data['url'].apply(lambda x: x.count('-'))
data['at_count'] = data['url'].apply(lambda x: x.count('@'))
data['special_char_count'] = data['url'].apply(lambda x: sum(not c.isalnum() for c in x))

# Define features and labels
X = data[['url_length', 'has_https', 'dot_count', 'hyphen_count', 'at_count', 'special_char_count']]
y = data['label']

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, 'phishing_detector.pkl')

print("✅ Model trained and saved successfully as phishing_detector.pkl")
