import pickle
import pika
import requests

QUEUE_NAME = 'scrape_queue'
MAX_PRIORITY = 100

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
# channel.queue_declare(queue=QUEUE_NAME, arguments = {'x-max-priority': MAX_PRIORITY})
session = requests.Session()


def scrape(request):
    try:
        response = session.send(request.prepare())
        print(f'success scraped {response.url}')
    except requests.RequestException:
        print(f'error occurred when scraping {request.url}')


while True:
    method_frame, header, body = channel.basic_get(
        queue=QUEUE_NAME, auto_ack=True)
    if body:
        request = pickle.loads(body)
        print(f'Get {request}')
        scrape(request)

# def callback(ch, method, properties, body):
#     print(f"Get {body}")
#
# channel.basic_consume(queue='scrape', auto_ack=True, on_message_callback=callback)
#
# channel.start_consuming()

# while True:
#     input()
#     method_farme, header, body = channel.basic_get(
#         queue=QUEUE_NAME, auto_ack=True)
#     if body:
#         print(f'Get {body}')
