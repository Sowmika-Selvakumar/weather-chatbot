from flask import Flask, request, jsonify
import requests
import pyttsx3
import nltk
import re

app = Flask(__name__)

API_KEY = "your_api_key_here"  # Replace with your real API key

# Function to extract city from user message
def extract_city(user_input):
    # Naive approach: look for the word after "in"
    match = re.search(r'in\s+([A-Za-z\s]+)', user_input)
    if match:
        return match.group(1).strip()
    return None

# Function to fetch weather data
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    if data.get("cod") != 200:
        return "Sorry, I couldn't find that city's weather."
    
    weather = data['weather'][0]['description']
    temp = data['main']['temp']
    return f"The weather in {city} is {weather} with a temperature of {temp}°C."

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    city = extract_city(user_message)
    if city:
        bot_response = get_weather(city)
    else:
        bot_response = "Please tell me the city you'd like the weather for."

    return jsonify({"response": bot_response})

if __name__ == '__main__':
    app.run(debug=True)
