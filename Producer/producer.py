import pika 
from fastapi import FastAPI
from prometheus_client import Counter, generate_latest, REGISTRY
from starlette.responses import Response
import json
import time

app = FastAPI()
request_counter = Counter('data_produced_total','Total data produced')

def send_to_rabbitmq(data):
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='data_stream',durable=True)
    channel.basic_publish(exchange='',routing_key='data_stream',body=json.dumps(data))
    connection.close()
    
@app.post('/produce')
async def produce_data():
        data={'timestamp':time.time(),'value':'Simple streamed data'}
        send_to_rabbitmq(data)
        request_counter.inc()
        return {'Status':'Data sent to RabbitMQ'}

@app.get('/metrics')
async def metrics():
    return Response(generate_latest(REGISTRY),media_type='text/plain')
        