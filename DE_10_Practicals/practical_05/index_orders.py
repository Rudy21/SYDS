import pandas as pd
from elasticsearch import Elasticsearch, helpers

df = pd.read_csv("data/orders_clean.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
es = Elasticsearch("http://localhost:9200")
if not es.ping():
    raise ConnectionError("Elasticsearch is not reachable")
actions = []
for row in df.to_dict(orient="records"):
    if pd.notna(row.get("order_date")):
        row["order_date"] = pd.Timestamp(row["order_date"]).isoformat()
    actions.append({"_index":"orders-2026", "_id":str(row["order_id"]), "_source":row})
ok, errors = helpers.bulk(es, actions, raise_on_error=False)
print("Indexed:", ok, "errors:", len(errors))
