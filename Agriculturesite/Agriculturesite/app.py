from flask import Flask, render_template, request, flash, redirect, url_for
import numpy as np
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
import pickle
import requests
import datetime
import os

app = Flask(__name__)

# Initialize and fit LabelEncoder for food prediction
le = LabelEncoder()
le.fit(['Pineapple', 'Watermelon', 'Banana', 'Peach', 'Mango', 'Orange',
        'Strawberry', 'Plum', 'Cherry', 'Papaya', 'Grape', 'Lemon',
        'Raspberry', 'Blueberry', 'Lime', 'Blackberry', 'Pomegranate',
        'Pear', 'Kiwi', 'Apple'])

# Load the trained models
food_quality_model = joblib.load('model.joblib')
crop_yield_model = pickle.load(open('dtr.pkl', 'rb'))
preprocessor = pickle.load(open('preprocessor.pkl', 'rb'))
crop_recommendation_model = pickle.load(open('model.pkl', 'rb'))
ms = pickle.load(open('minmaxscaler.pkl', 'rb'))
sc = pickle.load(open('standscaler.pkl', 'rb'))
model = pickle.load(open('classifier.pkl', 'rb'))
ferti = pickle.load(open('fertilizer.pkl', 'rb'))

# Load water usage prediction model
water_usage_model = joblib.load('linear_regression_model.joblib')

crop_mapping = {
    'Wheat': 1,
    'Rice': 2,
    'Corn': 3,
    # Add more crop types with corresponding numeric values
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/market')
def market():
    return render_template('market.html')

@app.route('/selling')
def selling():
    return render_template('selling.html')

@app.route('/sell')
def sell():
    return render_template('sell.html')

@app.route('/buy')
def buy():
    return render_template('buy.html')

@app.route('/Water')
def Water():
    return render_template('Water.html')

@app.route('/rotation')
def rotation():
    return render_template('rotation.html')

@app.route('/fooditems')
def fooditems():
    return render_template('fooditems.html')

@app.route('/scheme')
def scheme():
    return render_template('scheme.html')

@app.route('/calc')
def calc():
    return render_template('calc.html')

@app.route('/index1')
def index1():
    return render_template('index1.html')

@app.route('/marketing')
def marketing():
    return render_template('marketing.html')

@app.route('/wheather')
def wheather():
    return render_template('wheather.html')

@app.route('/recomended')
def recomended():
    return render_template('recomended.html')

@app.route('/crop')
def crop():
    return render_template('crop.html')

@app.route('/croprotation')
def croprotation():
    return render_template('croprotation.html')

@app.route('/input')
def input():
    return render_template('input.html')

@app.route('/input1')
def input1():
    return render_template('input1.html')

@app.route('/output1')
def output1():
    return render_template('output1.html')

@app.route('/croprecomended')
def croprecomended():
    return render_template('croprecomended.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/info')
def info():
    return render_template('info.html')

@app.route('/yeild')
def yeild ():
    return render_template('yeild.html')

@app.route('/water_usage.html')
def water_usage():
    return render_template('water_usage.html')

@app.route('/fertilizer.html')
def fertilizer():
    return render_template('fertilizer.html')

@app.route('/result')
def result():
    return render_template('result.html')

# Prediction route for food quality
@app.route('/predict_food_quality', methods=['POST'])
def predict_food_quality():
    try:
        if request.method == 'POST':
            features = [
                le.transform([request.form['name']])[0],
                float(request.form['freshness']),
                float(request.form['color_intensity']),
                float(request.form['ph_level']),
                float(request.form['moisture_content']),
                float(request.form['sugar_content']),
                encode_texture(request.form['texture']),
                float(request.form['odor_intensity']),
                float(request.form['nutritional_value']),
                float(request.form['shelf_life']),
                1 if request.form['presence_of_additives'] == 'Yes' else 0
            ]
            features = np.array(features).reshape(1, -1)
            prediction = food_quality_model.predict(features)[0]
            return render_template('result.html', prediction=prediction, name=request.form['name'])
    except KeyError as e:
        return render_template('error.html', error=f"Missing data: {e}")
    except ValueError as e:
        return render_template('error.html', error=f"Invalid data: {e}")

# Prediction route for crop yield
@app.route('/predict_crop_yield', methods=['POST'])
def predict_crop_yield():
    if request.method == 'POST':
        features = np.array([[request.form['Year'], request.form['average_rain_fall_mm_per_year'],
                             request.form['pesticides_tonnes'], request.form['avg_temp'], request.form['Area'], request.form['Item']]], dtype=object)
        transformed_features = preprocessor.transform(features)
        prediction = crop_yield_model.predict(transformed_features).reshape(1, -1)
        return render_template('index1.html', prediction=prediction)

# Prediction route for crop recommendation
@app.route('/predict_crop', methods=['POST'])
def predict_crop():
    try:
        if request.method == 'POST':
            N, P, K, temp, humidity, ph, rainfall = map(float, [
                request.form['Nitrogen'], request.form['Phosporus'], request.form['Potassium'],
                request.form['Temperature'], request.form['Humidity'], request.form['Ph'], request.form['Rainfall']
            ])
            feature_list = np.array([[N, P, K, temp, humidity, ph, rainfall]]).reshape(1, -1)
            scaled_features = sc.transform(ms.transform(feature_list))
            prediction = crop_recommendation_model.predict(scaled_features)[0]
            crop_dict = {1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 6: "Papaya", 7: "Orange",
                         8: "Apple", 9: "Muskmelon", 10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
                         14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 18: "Mothbeans",
                         19: "Pigeonpeas", 20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"}
            result = crop_dict.get(int(round(prediction)), "No suitable crop found")
            return render_template('croprecomended.html', result=result)
    except Exception as e:
        return render_template('error.html', error=f"An error occurred: {e}")

# Prediction route for fertilizer recommendation
@app.route('/predict_fertilizer', methods=['POST'])
def predict_fertilizer():
    try:
        input_values = [int(request.form[key]) for key in ['temp', 'humid', 'mois', 'soil', 'crop', 'nitro', 'pota', 'phos']]
        res = ferti.classes_[model.predict([input_values])]
        return render_template('fertilizer.html', x=f' Fertilizer  {res}')
    except Exception as e:
        return render_template('error.html', error=f"An error occurred: {e}")

# Prediction route for water usage
@app.route('/predict_water_usage', methods=['POST'])
def predict_water_usage():
    try:
        input_data = {
            'SoilMoisture': float(request.form['SoilMoisture']),
            'SoilTemperature': float(request.form['SoilTemperature']),
            'AirTemperature': float(request.form['AirTemperature']),
            'Humidity': float(request.form['Humidity']),
            'pH': float(request.form['pH']),
            'CropType': crop_mapping[request.form['CropType']],
            'SolarRadiation': float(request.form['SolarRadiation']),
            'WindSpeed': float(request.form['WindSpeed'])
        }
        input_df = pd.DataFrame([input_data])
        predicted_water_usage = water_usage_model.predict(input_df)[0]
        return render_template('water_usage.html', prediction=predicted_water_usage)
    except Exception as e:
        return f"Error in prediction: {e}"

# Helper function to encode texture
def encode_texture(texture):
    texture_mapping = {'smooth': 0, 'rough': 1, 'bumpy': 2}
    return texture_mapping.get(texture, -1)

client = 0

# Flask routes
def wheather():
    # Default values for demonstration
    city = "Burundi"
    temp = 25
    description = "Clear sky"
    day = datetime.date.today()
    return render_template('wheather.html', city=city, temp=temp, description=description, day=day)

@app.route("/pred", methods=['POST'])
def pred():
    city = request.form['city'] if request.method == 'POST' else 'Burundi'

    # API request to get weather data
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=309fddfa44efbd7f2f7c6d5e3ea0436a'
    PARAMS = {'units': 'metric'}
    data = requests.get(url, params=PARAMS).json()

    # Check if weather data is available
    if 'main' not in data:
        flash('Weather information for the selected city is not available. Please enter a valid city name.', 'error')
        return redirect(url_for('wheather'))

    try:
        # Extracting weather information
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        max_temp = data['main']['temp_max']
        min_temp = data['main']['temp_min']
        pressure = data['main']['pressure']
        cloudiness = data['clouds']['all']
        sunrise = datetime.datetime.fromtimestamp(data['sys']['sunrise'])
        sunset = datetime.datetime.fromtimestamp(data['sys']['sunset'])

        # Weather alerts
        hot_alert = '(Alert) It is hot today! Consider wearing light clothes and staying hydrated.' if temp >= 40 else None
        cold_alert = '(Alert) It is cold today! Don\'t forget to bundle up.' if temp <= 10 else None

        # Construct report message
        report_message = f"Weather report for {city}:\nTemperature: {temp}°C\nDescription: {description}\n" \
                         f"Humidity: {humidity}%\nWind Speed: {wind_speed} m/s\nMax Temperature: {max_temp}°C\n" \
                         f"Min Temperature: {min_temp}°C\nPressure: {pressure} hPa\nCloudiness: {cloudiness}%\n" \
                         f"Sunrise: {sunrise}\nSunset: {sunset}\n"
        if hot_alert:
            report_message += f"{hot_alert}\n"
        if cold_alert:
            report_message += f"{cold_alert}\n"

        # Send report message via SMS and WhatsApp
        print(report_message)

    except KeyError:
        flash('Error retrieving weather information. Please try again.', 'error')
        return redirect(url_for('wheather'))

    day = datetime.date.today()
    image_url = "https://example.com/default_image.jpg"

    return render_template('wheather.html', description=description, temp=temp, humidity=humidity,
                           wind_speed=wind_speed, max_temp=max_temp, min_temp=min_temp, pressure=pressure,
                           cloudiness=cloudiness, day=day, city=city, sunrise=sunrise,
                           sunset=sunset, hot_alert=hot_alert, cold_alert=cold_alert, image_url=image_url)

if __name__ == '__main__':
    app.run(debug=True)
