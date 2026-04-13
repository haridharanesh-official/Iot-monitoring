import paho.mqtt.client as mqtt
import json
from config import *
from validator import validate_sensor_data
from influx_client import write_data
from logger import log_info, log_error

def on_connect(client, userdata, flags, rc):
    log_info("Connected to MQTT Broker")
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        data = json.loads(payload)

        if not validate_sensor_data(data):
            log_error(f"Invalid Data: {data}")
            return

        write_data(data)
        log_info(f"Data Stored: {data}")

    except Exception as e:
        log_error(f"Processing Error: {e}")

def start_mqtt():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_forever()
