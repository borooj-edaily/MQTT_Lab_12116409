import paho.mqtt.client as mqtt
import time

student_id = "12116409"

client = mqtt.Client()
client.connect("localhost", 1883)

for i in range(5):
    message = f"People Count: {i+1} - StudentID:{student_id}"
    client.publish("sensor/people_counter", message)
    print(f"Published: {message}")
    time.sleep(2)

client.disconnect()
