import pika
import json
import time 



def connect_rabbitmq():
    retries= 5
    while retries>0:
        try:       
            connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
            print('Connected to RabbitMQ')
            return connection
        except pika.exceptions.AMQPConnectionError as e:
            print(f'RabbitMQ connection failed: {e}. Retrying in 5 sec')
            retries-=1
            time.sleep(5)
    raise Exception("Failed to connect to RabbitMQ after retries")

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(f"Received: {data}")
    ch.basic_ack(delivery_tag=method.delivery_tag)
    
    

connection = connect_rabbitmq()

channel = connection.channel()
channel.queue_declare(queue='data_stream', durable=True)

channel.basic_consume(queue='data_stream', on_message_callback=callback)


print('waiting for messages...')
channel.start_consuming()
    


