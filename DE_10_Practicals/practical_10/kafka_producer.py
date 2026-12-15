import json,time
from datetime import datetime,timezone
from kafka import KafkaProducer
p=KafkaProducer(bootstrap_servers="localhost:9092",value_serializer=lambda x:json.dumps(x).encode(),acks="all",retries=5)
for n in range(1,21):
    event={"order_id":9000+n,"customer_id":200+n,"product":["Laptop","Phone","Tablet"][n%3],
           "amount":500+n*25,"city":["Mumbai","Thane","Pune"][n%3],
           "event_time":datetime.now(timezone.utc).isoformat()}
    p.send("orders",event).get(timeout=15); print("Published:",event); time.sleep(.5)
p.flush(); p.close()
