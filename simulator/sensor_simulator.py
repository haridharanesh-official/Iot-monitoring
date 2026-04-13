import paho.mqtt.client as mqtt
import json, time, random

client = mqtt.Client()
client.connect("localhost", 1883)

while True:
    data = {
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 90), 2)
    }

    if random.random() < 0.1:
        data["temperature"] = 999

    client.publish("pi/sensor", json.dumps(data))
    print("Sent:", data)

    time.sleep(2)
