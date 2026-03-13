import pandas as pd

# Load dataset
def load_data(path):
    data = pd.read_csv(path)
    return data

# Detect weak modules
def detect_weak_modules(data):
    weak = data[data["avg_score"] < 60]
    return weak

# Detect modules where students drop off
def detect_dropoff(data):
    dropoff = data[data["completion_rate"] < 65]
    return dropoff

# Detect low engagement modules
def detect_low_engagement(data):
    low = data[data["engagement"] < 60]
    return low