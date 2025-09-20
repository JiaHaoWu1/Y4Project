

from flask import Flask, jsonify
from data_processing import fetch_weather_data, process_weather_data

app = Flask(__name__)

@app.route('/data/<city>')
def get_city_data(city):
    data = fetch_weather_data(city)
    weather_info = process_weather_data(data)
    return jsonify(weather_info)

if __name__ == '__main__':
    app.run(debug=True)
