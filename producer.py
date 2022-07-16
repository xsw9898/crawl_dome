import pickle
import pika
import requests

QUEUE_NAME = 'scrape_queue'
MAX_PRIORITY = 100
TOTAL = 100

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
# channel.queue_declare(queue=QUEUE_NAME, arguments={'x-max-priority': MAX_PRIORITY}, durable=True)
channel.queue_declare(queue=QUEUE_NAME, durable=True)

for i in range(1, TOTAL + 1):
    url = f'https://ssr1.scrape.center/datail/{i}'
    request = requests.Request('GET', url)
    channel.basic_publish(exchange='',
                          routing_key=QUEUE_NAME,
                          properties=pika.BasicProperties(
                              delivery_mode=2,
                          ),
                          body=pickle.dumps(request))
    print(f'Put request of {url}')

# while True:
#     data = input()
#     channel.basic_publish(exchange='',
#                           routing_key=QUEUE_NAME,
#                           body=data)
#     print(f'Put {data}')

# while True:
#     date, priority = input().split()
#     channel.basic_publish(exchange='',
#                           routing_key=QUEUE_NAME,
#                           properties=pika.BasicProperties(
#                               priority=int(priority),),
#                           body=date)
#     print(f'Put {date}')

# while True:
#     date, priority = input().split()
#     channel.basic_publish(exchange='',
#                           routing_key=QUEUE_NAME,
#                           properties=pika.BasicProperties(
#                               priority=int(priority),
#                               delivery_mode=2,
#                           ),
#                           body=date)
#     print(f'Put {date}')
