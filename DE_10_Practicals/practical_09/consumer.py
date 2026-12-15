import json
from kafka import KafkaConsumer
c=KafkaConsumer("orders",bootstrap_servers="localhost:9092",auto_offset_reset="earliest",
                enable_auto_commit=True,group_id="orders-python-lab",
                value_deserializer=lambda b:json.loads(b.decode()))
print("Listening; Ctrl+C to stop")
try:
    for m in c: print(m.topic,m.partition,m.offset,m.value)
except KeyboardInterrupt: pass
finally: c.close()
