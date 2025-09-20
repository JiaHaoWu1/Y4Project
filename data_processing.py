import requests
#通过api获取指定城市的天气数据。


def fetch_weather_data(city):
    api_key = '04fe13067d77406c972123639253101'
    url = f'http://api.weatherapi.com/v1/current.json?q={city}&key={api_key}'

    try:
        response = requests.get(url)
        response.raise_for_status()  # 200?
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

#从api返回的原始数据中提取所需的天气信息，并将其整理为结构化数据
def process_weather_data(data):

    if data and 'location' in data and 'current' in data:
        location = data['location']
        current = data['current']

        weather_info = {
            'city': location.get('name', 'Unknown City'),
            'temperature': current.get('temp_c', 'N/A'),
            'humidity': current.get('humidity', 'N/A'),
            'wind_speed': current.get('wind_kph', 'N/A')
        }

        return weather_info
    else:
        print("Error: Missing expected data fields.")
        return None
