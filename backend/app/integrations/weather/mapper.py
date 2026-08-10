def map_weather_response(data):

    current = data["current"]


    return {

        "temperature":
            current["temperature_2m"],


        "feels_like":
            current["apparent_temperature"],


        "humidity":
            current["relative_humidity_2m"],


        "wind_speed":
            current["wind_speed_10m"],


        "weather_code":
            current["weather_code"],

        "precipitation_probability":
            current["precipitation_probability"]

    }