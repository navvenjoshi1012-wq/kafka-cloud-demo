from confluent_kafka import Producer

conf = {
    'bootstrap.servers': 'YOUR_BOOTSTRAP',
    'security.protocol': 'SASL_SSL',
    'sasl.mechanism': 'PLAIN',
    'sasl.username': 'YOUR_KEY',
    'sasl.password': 'YOUR_SECRET'
}

producer = Producer(conf)

producer.produce("demo-topic", "Hello from Codespaces")
producer.flush()

print("Message Sent")
