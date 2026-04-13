from influxdb_client import InfluxDBClient, Point
from config import *
from logger import log_error

client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = client.write_api()

def write_data(data):
    try:
        point = Point("environment") \
            .field("temperature", float(data["temperature"])) \
            .field("humidity", float(data["humidity"]))

        write_api.write(bucket=INFLUX_BUCKET, record=point)

    except Exception as e:
        log_error(f"InfluxDB Write Error: {e}")
