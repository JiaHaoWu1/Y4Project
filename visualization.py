import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import os
from db_utils import get_db_connection

def plot_weather(city, filename):
    """
    生成三合一图表（温度、湿度、风速）
    """
    db = get_db_connection()
    if not db:
        print("Failed to connect to the database.")
        return

    try:
        cursor = db.cursor(dictionary=True)
        query = """
            SELECT temperature, humidity, wind_speed, timestamp 
            FROM weather 
            WHERE city = %s 
            ORDER BY timestamp DESC
        """
        cursor.execute(query, (city,))
        data = cursor.fetchall()

        if not data or len(data) < 2:
            print("Not enough data to generate a trend chart.")
            return


        timestamps = [row['timestamp'] for row in data]
        temperatures = [row['temperature'] for row in data]
        humidities = [row['humidity'] for row in data]
        wind_speeds = [row['wind_speed'] for row in data]


        plt.figure(figsize=(12, 6))
        plt.plot(timestamps, temperatures, marker='o', linestyle='-', color='b', label='Temperature (°C)')
        plt.plot(timestamps, humidities, marker='s', linestyle='--', color='g', label='Humidity (%)')
        plt.plot(timestamps, wind_speeds, marker='^', linestyle='-.', color='r', label='Wind Speed (kph)')


        ax = plt.gca()
        time_range = max(timestamps) - min(timestamps)

        # 动态调整刻度间隔
        if time_range.total_seconds() <= 86400:  # 如果时间范围小于等于 24 小时
            ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))  # 每小时一个刻度
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))  # 显示小时和分钟
        elif time_range.total_seconds() <= 604800:  # 如果时间范围小于等于 7 天
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))  # 每天一个刻度
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))  # 显示日期
        else:  # 如果时间范围大于 7 天
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))  # 每 3 天一个刻度
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))  # 显示日期


        plt.xlabel("Time")
        plt.ylabel("Value")
        plt.title(f"Weather Trends in {city}")
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()


        os.makedirs("static", exist_ok=True)


        file_path = f"static/{filename}"
        plt.savefig(file_path)
        plt.close()
        print(f"Weather plot saved: {file_path}")
    except Exception as e:
        print(f"Error generating plot: {e}")
    finally:
        cursor.close()
        db.close()

def plot_temperature(city, filename):
    """
    生成气温图表
    """
    db = get_db_connection()
    if not db:
        print("Failed to connect to the database.")
        return

    try:
        cursor = db.cursor(dictionary=True)
        query = """
            SELECT temperature, timestamp 
            FROM weather 
            WHERE city = %s 
            ORDER BY timestamp DESC
        """
        cursor.execute(query, (city,))
        data = cursor.fetchall()

        if not data or len(data) < 2:
            print("Not enough data to generate a temperature chart.")
            return


        timestamps = [row['timestamp'] for row in data]
        temperatures = [row['temperature'] for row in data]


        plt.figure(figsize=(10, 5))
        plt.plot(timestamps, temperatures, marker='o', linestyle='-', color='b', label='Temperature (°C)')


        ax = plt.gca()
        time_range = max(timestamps) - min(timestamps)
        if time_range.total_seconds() <= 86400:
            ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        elif time_range.total_seconds() <= 604800:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        else:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))


        plt.xlabel("Time")
        plt.ylabel("Temperature (°C)")
        plt.title(f"Temperature Trends in {city}")
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()


        os.makedirs("static", exist_ok=True)
        file_path = f"static/{filename}"
        plt.savefig(file_path)
        plt.close()
        print(f"Temperature plot saved: {file_path}")
    except Exception as e:
        print(f"Error generating temperature plot: {e}")
    finally:
        cursor.close()
        db.close()

def plot_humidity(city, filename):
    """
    生成湿度图表
    """
    db = get_db_connection()
    if not db:
        print("Failed to connect to the db")
        return

    try:
        cursor = db.cursor(dictionary=True)
        query = """
            SELECT humidity, timestamp 
            FROM weather 
            WHERE city = %s 
            ORDER BY timestamp DESC
        """
        cursor.execute(query, (city,))
        data = cursor.fetchall()

        if not data or len(data) < 2:
            print("Not enough data to generate a humidity chart.")
            return


        timestamps = [row['timestamp'] for row in data]
        humidities = [row['humidity'] for row in data]


        plt.figure(figsize=(10, 5))
        plt.plot(timestamps, humidities, marker='s', linestyle='--', color='g', label='Humidity (%)')


        ax = plt.gca()
        time_range = max(timestamps) - min(timestamps)
        if time_range.total_seconds() <= 86400:
            ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        elif time_range.total_seconds() <= 604800:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        else:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))


        plt.xlabel("Time")
        plt.ylabel("Humidity (%)")
        plt.title(f"Humidity Trends in {city}")
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()


        os.makedirs("static", exist_ok=True)
        file_path = f"static/{filename}"
        plt.savefig(file_path)
        plt.close()
        print(f"Humidity plot saved: {file_path}")
    except Exception as e:
        print(f"Error generating humidity plot: {e}")
    finally:
        cursor.close()
        db.close()

def plot_wind_speed(city, filename):
    """
    生成风速图表
    """
    db = get_db_connection()
    if not db:
        print("Failed to connect to the database.")
        return

    try:
        cursor = db.cursor(dictionary=True)
        query = """
            SELECT wind_speed, timestamp 
            FROM weather 
            WHERE city = %s 
            ORDER BY timestamp DESC
        """
        cursor.execute(query, (city,))
        data = cursor.fetchall()

        if not data or len(data) < 2:
            print("Not enough data to generate a wind speed chart.")
            return


        timestamps = [row['timestamp'] for row in data]
        wind_speeds = [row['wind_speed'] for row in data]


        plt.figure(figsize=(10, 5))
        plt.plot(timestamps, wind_speeds, marker='^', linestyle='-.', color='r', label='Wind Speed (kph)')


        ax = plt.gca()
        time_range = max(timestamps) - min(timestamps)
        if time_range.total_seconds() <= 86400:
            ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        elif time_range.total_seconds() <= 604800:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        else:
            ax.xaxis.set_major_locator(mdates.DayLocator(interval=3))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))


        plt.xlabel("Time")
        plt.ylabel("Wind Speed (kph)")
        plt.title(f"Wind Speed Trends in {city}")
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()


        os.makedirs("static", exist_ok=True)
        file_path = f"static/{filename}"
        plt.savefig(file_path)
        plt.close()
        print(f"Wind speed plot saved: {file_path}")
    except Exception as e:
        print(f"Error generating wind speed plot: {e}")
    finally:
        cursor.close()
        db.close()