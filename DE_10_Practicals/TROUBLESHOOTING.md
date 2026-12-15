# Troubleshooting
- Port conflict: change the host-side port mapping or stop the process already using that port.
- Airflow DAG missing: inspect `docker compose logs airflow`; check that `dags/` is mounted.
- Python on host to PostgreSQL: use localhost:5432. Container to container: use service name postgres:5432.
- Airflow container to host PostgreSQL: `host.docker.internal`; on Linux add `extra_hosts: ["host.docker.internal:host-gateway"]`. Alternatively configure all services on a shared Docker network and use `postgres`.
- NiFi startup: wait a few minutes; inspect `docker compose logs nifi`; use HTTPS.
- Kafka host producer: localhost:9092. NiFi container: kafka:29092.
- Elasticsearch/Kibana startup: check Docker memory and `docker compose logs elasticsearch kibana`.
- Remove persistent lab data only with `docker compose down -v`.
