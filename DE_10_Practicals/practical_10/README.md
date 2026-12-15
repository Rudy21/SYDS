# 10. Build a data pipeline with Kafka and NiFi

## A. Start services
`docker compose up -d zookeeper kafka nifi`

## B. Publish events
Run `python practical_10/kafka_producer.py`.

## C. Configure NiFi
1. Open https://localhost:8443/nifi and create a process group `Kafka Orders Ingestion`.
2. Add the Kafka consumer processor available in your NiFi release (for NiFi 2.x, use the corresponding ConsumeKafka processor).
3. Bootstrap servers: `kafka:29092` (NiFi is inside Docker).
4. Topic: `orders`.
5. Configure the processor for raw JSON/text or a suitable record reader, as required by the processor.
6. Connect success to `PutFile`.
7. Set output directory to `/opt/nifi/nifi-current/data/kafka-orders` (the directory is mounted to the host `data` folder).
8. Start the processor and run the Python producer.
9. Inspect the resulting files under `data/kafka-orders`.

Host Python uses `localhost:9092`; NiFi uses the internal Docker address `kafka:29092`. The producer publishes events to Kafka, Kafka retains them in topic partitions, and NiFi consumes them as FlowFiles and writes them to storage. Processor properties vary slightly by NiFi release.
