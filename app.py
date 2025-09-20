from flask import Flask, jsonify, render_template, send_file
from data_processing import fetch_weather_data, process_weather_data
from visualization import plot_weather, plot_temperature, plot_humidity, plot_wind_speed
from db_utils import get_db_connection
from datetime import datetime, timedelta
import logging
import uuid

app = Flask(__name__, static_folder='static')

logging.basicConfig(level=logging.ERROR)

# get data from db
@app.route('/data')
def get_data():
    db = get_db_connection()
    if not db:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM weather ORDER BY timestamp DESC LIMIT 50")
        data = cursor.fetchall()
        return jsonify(data)
    except Exception as e:
        logging.error(f"Error fetching data: {e}")
        return jsonify({"error": "An error occurred while fetching data"}), 500
    finally:
        cursor.close()
        db.close()

# get city data store in db
@app.route('/weather/<city>')
def get_weather(city):
    try:
        raw_data = fetch_weather_data(city)
        if raw_data:
            weather_info = process_weather_data(raw_data)
            if weather_info:
                if not is_data_duplicate(city, weather_info):
                    store_weather_data(weather_info)

                # only one filename and generate chart
                chart_filename = f"{city}_weather_{uuid.uuid4().hex}.png"
                plot_weather(city, chart_filename)

                return render_template('weather.html',
                                      city=weather_info['city'],
                                      temperature=weather_info['temperature'],
                                      humidity=weather_info['humidity'],
                                      wind_speed=weather_info['wind_speed'],
                                      chart_path=chart_filename)
            else:
                logging.error("Error processing weather data")
                return jsonify({"error": "Error processing weather data"}), 500
        else:
            logging.error("Error fetching weather data")
            return jsonify({"error": "Error fetching weather data"}), 500
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return jsonify({"error": "An unexpected error occurred"}), 500

# chekc if recent data in db
def is_data_recent(city):
    db = get_db_connection()
    if not db:
        return False

    try:
        cursor = db.cursor()
        query = """
            SELECT timestamp FROM weather
            WHERE city = %s ORDER BY timestamp DESC LIMIT 1
        """
        cursor.execute(query, (city,))
        result = cursor.fetchone()
        if result:
            last_updated = result[0]
            if last_updated and (datetime.utcnow() - last_updated) < timedelta(hours=1):
                return True
        return False
    finally:
        cursor.close()
        db.close()

# check if duplicate
def is_data_duplicate(city, new_data):
    db = get_db_connection()
    if not db:
        return False

    try:
        cursor = db.cursor(dictionary=True)
        query = """
            SELECT temperature, humidity, wind_speed 
            FROM weather 
            WHERE city = %s 
            ORDER BY timestamp DESC 
            LIMIT 1
        """
        cursor.execute(query, (city,))
        result = cursor.fetchone()
        if result:
            return (
                result['temperature'] == new_data['temperature'] and
                result['humidity'] == new_data['humidity'] and
                result['wind_speed'] == new_data['wind_speed']
            )
        return False
    finally:
        cursor.close()
        db.close()

# store weather dta to db
def store_weather_data(weather_info):
    db = get_db_connection()
    if not db:
        return

    try:
        cursor = db.cursor()
        query = """INSERT INTO weather (city, temperature, humidity, wind_speed)
                   VALUES (%s, %s, %s, %s)"""
        cursor.execute(query, (
            weather_info['city'], weather_info['temperature'], weather_info['humidity'], weather_info['wind_speed']))
        db.commit()
        print(f"Weather data for {weather_info['city']} inserted")
    except Exception as e:
        logging.error(f"error store weather data: {e}")
    finally:
        cursor.close()
        db.close()



# UPDATE w
@app.route('/update_weather/<city>')
def update_weather(city):
    try:
        raw_data = fetch_weather_data(city)
        if raw_data:
            weather_info = process_weather_data(raw_data)
            if weather_info:
                if not is_data_duplicate(city, weather_info):
                    store_weather_data(weather_info)
                return jsonify({"message": "weather data updated"})
            else:
                logging.error("Error processing weather data")
                return jsonify({"error": "Error processing weather data"}), 500
        else:
            logging.error("Error fetching weather data")
            return jsonify({"error": "error fetching weatherdata"}), 500
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return jsonify({"error": "unexpected error occurred"}), 500



# visualzation chart
@app.route('/visualize/<city>')
def visualize_weather(city):
    try:
        chart_filename = f"{city}_weather_{uuid.uuid4().hex}.png"
        plot_weather(city, chart_filename)
        return send_file(f"static/{chart_filename}", mimetype='image/png')
    except Exception as e:
        logging.error(f"error generating : {e}")
        return jsonify({"error": " a error occurred ..."}), 500
@app.route('/detailed_weather/<city>')
def detailed_weather(city):
    try:

        temp_filename = f"{city}_temperature_{uuid.uuid4().hex}.png"
        plot_temperature(city, temp_filename)

        humidity_filename = f"{city}_humidity_{uuid.uuid4().hex}.png"
        plot_humidity(city, humidity_filename)

        wind_filename = f"{city}_wind_{uuid.uuid4().hex}.png"
        plot_wind_speed(city, wind_filename)

        # 渲染
        return render_template('detailed_weather.html',
                              city=city,
                              temp_chart=temp_filename,
                              humidity_chart=humidity_filename,
                              wind_chart=wind_filename)
    except Exception as e:
        logging.error(f"Error generating detailed weather charts: {e}")
        return jsonify({"error": "An error occurred while generating detailed weather charts"}), 500

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)