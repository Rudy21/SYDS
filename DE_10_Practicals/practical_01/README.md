# 1. Install and configure the platforms
Run `docker compose up -d` from the project root. Check with `docker compose ps`.
Open the URLs in the root README. Use pgAdmin to register a server:
Host `postgres` if pgAdmin's container connects to the database; port 5432; database `dataeng`; user `dataeng`; password `dataeng123`.
For host Python use `localhost:5432`.
Generate the common sample dataset using `python generate_data.py`.
Useful diagnostics: `docker compose logs -f <service>` and `docker compose restart <service>`.
