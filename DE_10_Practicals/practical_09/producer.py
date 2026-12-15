import json,time
from datetime import datetime,timezone
from kafka import KafkaProducer
p=KafkaProducer(bootstrap_servers="localhost:9092",value_serializer=lambda x:json.dumps(x).encode(),acks="all",retries=5)
for i in range(1,11):
    event={"event_id":i,"order_id":5000+i,"customer_id":100+i,"amount":250+i*10,
           "city":["Mumbai","Pune","Thane"][i%3],"event_time":datetime.now(timezone.utc).isoformat()}
    m=p.send("orders",event).get(timeout=15)
    print("Sent",m.topic,m.partition,m.offset,event); time.sleep(1)
p.flush(); p.close()
