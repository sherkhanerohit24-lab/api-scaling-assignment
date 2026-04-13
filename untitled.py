import requests
import pandas as pd

# API URL (Bangalore coordinates)
url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&hourly=temperature_2m,windspeed_10m"

# Fetch data
response = requests.get(url)
data = response.json()

# Extract hourly data
time = data['hourly']['time']
temperature = data['hourly']['temperature_2m']
windspeed = data['hourly']['windspeed_10m']

# Create DataFrame
df = pd.DataFrame({
    'time': time,
    'temperature_2m': temperature,
    'windspeed_10m': windspeed
})

# Convert time to datetime
df['time'] = pd.to_datetime(df['time'])

# Show first 5 rows
print(df.head())