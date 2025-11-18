# Example MQTT publisher (simulates sending a JSON alert)
import json
import time
import paho.mqtt.client as mqtt

MQTT_BROKER = 'test.mosquitto.org'
MQTT_PORT = 1883
TOPIC = 'akash/iot/door_alerts'

client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT, 60)

def send_alert(payload):
    client.publish(TOPIC, json.dumps(payload))

if __name__ == '__main__':
    payload = {
        'device': 'esp32-cam-1',
        'event': 'motion_detected',
        'timestamp': time.time()
    }
    send_alert(payload)
    print('Published alert to', TOPIC)
