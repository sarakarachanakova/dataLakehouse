"""
setup_buckets.py
----------------
Креира MinIO bucket-и за MIMIC-IV Data Warehouse пипелајнот.

Bucket структура:
  mimic-raw    – сирови CSV фајлови (MIMIC-IV Demo)
  mimic-bronze – прочистени Parquet/Delta фајлови (по ETL)
  mimic-gold   – star schema Delta табели (warehouse слој)

Употреба (внатре во Jupyter контејнер или локално):
  python setup_buckets.py
"""

import boto3
from botocore.exceptions import ClientError

MINIO_ENDPOINT  = "http://localhost:9000"   # надвор од Docker; внатре: http://minio:9000
ACCESS_KEY      = "minioadmin"
SECRET_KEY      = "minioadmin"
BUCKETS         = ["mimic-raw", "mimic-bronze", "mimic-gold"]


def get_client():
    return boto3.client(
        "s3",
        endpoint_url=MINIO_ENDPOINT,
        aws_access_key_id=ACCESS_KEY,
        aws_secret_access_key=SECRET_KEY,
    )


def create_buckets(client):
    existing = {b["Name"] for b in client.list_buckets().get("Buckets", [])}
    for bucket in BUCKETS:
        if bucket in existing:
            print(f"  [OK]  '{bucket}' веќе постои")
        else:
            client.create_bucket(Bucket=bucket)
            print(f"  [+]   '{bucket}' креиран")


def verify_buckets(client):
    buckets = [b["Name"] for b in client.list_buckets().get("Buckets", [])]
    print("\nАктивни bucket-и:")
    for b in buckets:
        print(f"  • {b}")


if __name__ == "__main__":
    print("Поврзување со MinIO ...")
    c = get_client()
    print("Креирање bucket-и ...")
    create_buckets(c)
    verify_buckets(c)
    print("\nГотово. MinIO е подготвен за MIMIC-IV пипелајнот.")
