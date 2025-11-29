import paho.mqtt.client as mqtt
import time

student_id = "12116409" 
client = mqtt.Client()
client.connect("localhost", 1883)

for i in range(5):
    message = f"Temperature: {20 + i}C - StudentID:{student_id}"
    client.publish("sensor/temperature", message)
    print(f"Published: {message}")
    time.sleep(2)

client.disconnect()
