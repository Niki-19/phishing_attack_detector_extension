import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle
import re

def extract_features(url):
    features = {
        'length': len(url),
        'has_https': int(url.startswith('https://')),
        'has_http': int(url.startswith('http://')),
        'has_www': int('www.' in url),
        'num_dots': url.count('.'),
        'num_hyphens': url.count('-'),
        'num_underscores': url.count('_'),
        'num_slashes': url.count('/'),
        'num_questionmarks': url.count('?'),
        'num_equals': url.count('='),
        'num_ats': url.count('@'),
        'num_ampersands': url.count('&'),
        'num_digits': sum(c.isdigit() for c in url),
        'num_letters': sum(c.isalpha() for c in url),
        'has_ip': int(bool(re.match(r'\d+\.\d+\.\d+\.\d+', url)))
    }
    return features

# Load the dataset
data = pd.read_csv(r'C:\Users\biswa\Downloads\phishing_detector_extension\model_training\phishing_dataset\urldata.csv')

# Extract features
X = data['url'].apply(extract_features).apply(pd.Series)
y = data['label'].apply(lambda x: 1 if x == 'bad' else 0)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")

# Save the model
with open('phishing_model.pkl', 'wb') as f:
    pickle.dump(model, f)