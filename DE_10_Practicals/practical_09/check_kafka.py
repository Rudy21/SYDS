from kafka import KafkaAdminClient
admin=KafkaAdminClient(bootstrap_servers="localhost:9092",client_id="lab-check")
print("Connected. Topics:",admin.list_topics())
admin.close()
