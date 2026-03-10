import pika

# conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
# channel = conn.channel()


# channel.exchange_declare('dlx-exchange', 'direct')
# channel.queue_declare('dlx')
# channel.queue_bind('dlx', 'dlx-exchange')
#
# channel.queue_declare("demo", arguments={'x-dead-letter-exchange': 'dlx-exchange', 'x-dead-letter-routing-key': 'dlx'})
# channel.basic_publish('', 'demo', '这是一条消息')
# channel.basic_publish('', 'demo', '这是第二条消息', properties=pika.BasicProperties(expiration='8000'))

conn = pika.BlockingConnection(
    pika.ConnectionParameters(
        host="192.168.8.188",
        port=5683,
        credentials=pika.PlainCredentials("sdg_user", "Password1234"),
    )
)
channel = conn.channel()


# def callback(ch, method, properties, body):
#     channel.basic_publish("sds", "l.*.*", body)
#     print(body)
#
#
# channel.queue_declare("codel", durable=True)
# channel.basic_consume("codel", on_message_callback=callback, auto_ack=True)


def callback(ch, method, properties, body):
    channel.basic_publish("sds", "c.*.*", body)
    print(body)


channel.queue_declare("codec", durable=True)
channel.basic_consume("codec", on_message_callback=callback, auto_ack=True)

channel.start_consuming()

channel.close()
conn.close()
