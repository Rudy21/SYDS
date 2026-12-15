import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/orders_raw.csv")
engine = create_engine("postgresql+psycopg2://dataeng:dataeng123@localhost:5432/dataeng")
df.to_sql("staging_orders", engine, if_exists="replace", index=False)

df["date_parsed"] = pd.to_datetime(df["order_date"], errors="coerce")
for c in ["quantity","unit_price","amount"]:
    df[c+"_num"] = pd.to_numeric(df[c], errors="coerce")
seen, reasons = set(), []
for _, r in df.iterrows():
    why=[]; oid=r["order_id"]
    if pd.isna(oid): why.append("missing_order_id")
    elif oid in seen: why.append("duplicate_order_id")
    else: seen.add(oid)
    if pd.isna(r["customer_id"]): why.append("missing_customer_id")
    if pd.isna(r["date_parsed"]): why.append("invalid_order_date")
    if pd.isna(r["quantity_num"]) or r["quantity_num"] <= 0: why.append("invalid_quantity")
    if pd.isna(r["unit_price_num"]) or r["unit_price_num"] <= 0: why.append("invalid_unit_price")
    if pd.isna(r["amount_num"]): why.append("invalid_amount")
    elif pd.notna(r["quantity_num"]) and pd.notna(r["unit_price_num"]):
        if abs(r["amount_num"] - r["quantity_num"]*r["unit_price_num"]) > .01: why.append("amount_mismatch")
    reasons.append(";".join(why))
df["rejection_reason"] = reasons
valid = df[df.rejection_reason == ""].copy()
rejected = df[df.rejection_reason != ""].copy()
cols=["order_id","customer_id","order_date","city","product","quantity","unit_price","status","amount"]
valid[cols].to_sql("valid_orders", engine, if_exists="replace", index=False)
rejected.to_sql("rejected_orders", engine, if_exists="replace", index=False)
print("Staged:",len(df),"Valid:",len(valid),"Rejected:",len(rejected))
print(rejected.rejection_reason.value_counts())
