# Data Engineering: 10 Python Practical Projects

This starter kit follows the 10 practicals in the supplied syllabus. It combines Python code with the actual platforms named in the syllabus. It is a classroom/lab setup, not production security configuration.

## Requirements
- Docker Desktop / Docker Engine with Docker Compose v2
- Python 3.10 or 3.11
- Around 8 GB RAM allocated to Docker is recommended

## Start the lab
1. Extract this ZIP and open a terminal in this folder.
2. Run `docker compose up -d`.
3. Run `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
4. Run `python generate_data.py` to create the sample data.
5. Follow the README inside each practical folder.

## Service URLs
- Airflow: http://localhost:8080 (admin / admin)
- NiFi: https://localhost:8443/nifi (nifiadmin / nifiadmin123)
- Elasticsearch: http://localhost:9200
- Kibana: http://localhost:5601
- PostgreSQL: localhost:5432 (dataeng / dataeng123)
- pgAdmin: http://localhost:5050 (admin@example.com / admin123)
- Kafka: localhost:9092
- ZooKeeper: localhost:2181

NiFi uses a self-signed local certificate. Accept the browser warning for this lab. First startup may take several minutes.

## Practical sequence
1. Infrastructure installation/configuration
2. Airflow pipeline
3. Python EDA
4. Airflow data cleaning
5. Kibana dashboard
6. Staging and validation
7. NiFi REST API with Python
8. Pipeline deployment
9. ZooKeeper and Kafka
10. Kafka + NiFi streaming pipeline

## Important network distinction
Python running on your computer connects to Kafka at `localhost:9092`. NiFi running inside Docker connects to Kafka at `kafka:29092`.

## Stop services
`docker compose down` stops containers but retains data. `docker compose down -v` also deletes persistent database/index data.
