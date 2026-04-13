# IoT Secure Monitoring System

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Configure InfluxDB token in backend/config.py

3. Run backend:
   python backend/main.py

4. Run simulator:
   python simulator/sensor_simulator.py

## Auto-start Service (Raspberry Pi)

Create service:
sudo nano /etc/systemd/system/iot.service

Paste:

[Unit]
Description=IoT Secure Monitoring
After=network.target

[Service]
ExecStart=/usr/bin/python3 /home/pi/iot-secure-monitoring/backend/main.py
Restart=always
User=pi

[Install]
WantedBy=multi-user.target

Enable:
sudo systemctl daemon-reexec
sudo systemctl enable iot
sudo systemctl start iot
