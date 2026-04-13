def validate_sensor_data(data):
    try:
        temp = float(data.get("temperature"))
        hum = float(data.get("humidity"))

        if not (-50 <= temp <= 100):
            return False

        if not (0 <= hum <= 100):
            return False

        return True

    except:
        return False
