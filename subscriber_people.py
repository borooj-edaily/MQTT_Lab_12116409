import paho.mqtt.client as mqtt

student_id = "12116409"

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    print(f"Received message: {message}")
    with open("people_log.txt", "a") as f:
        f.write(message + "\n")

client = mqtt.Client()
client.connect("localhost", 1883)
client.subscribe("sensor/people_counter")
client.on_message = on_message

print("People Counter Subscriber running…")
client.loop_forever()
