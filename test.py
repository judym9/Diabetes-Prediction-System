import requests

url = 'http://127.0.0.1:5000/predict'

samples = [
    {"inputs": [120, 70, 28.5, 35]},
    {"inputs": [200, 90, 40.2, 60]},
    {"inputs": [95, 65, 25.0, 28]},
    {"inputs": [180, 85, 33.0, 55]},
    {"inputs": [130, 75, 29.0, 42]},
    {"inputs": [150, 80, 31.5, 50]},
    {"inputs": [100, 68, 26.0, 30]},
    {"inputs": [170, 88, 34.0, 58]},
    {"inputs": [140, 72, 30.0, 45]},
    {"inputs": [160, 85, 32.5, 52]},
    {"inputs": [110, 66, 27.5, 33]},
    {"inputs": [190, 92, 36.0, 63]},
    {"inputs": [125, 78, 29.5, 40]},
    {"inputs": [155, 87, 33.5, 54]}, 
    {"inputs": [135, 80, 30.2, 47]},
    {"inputs" : [[148, 72, 33.6, 50]]}

]



for s in samples:
    response = requests.post(url, json=s)
    prob = response.json()["prediction_probability"]
    print(f"Input: {s['inputs']}, Prediction: {prob:.2f}")
