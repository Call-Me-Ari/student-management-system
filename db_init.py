import os
import pymysql
import json
from dotenv import load_dotenv

load_dotenv()

with open("database/schema.json", "r") as f:
    data = json.load(f)


def db_connect():
    conn = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=int(os.getenv("DB_PORT"))
    )
    return conn


def db_creation():
    conn = db_connect()
    cur = conn.cursor()

    cur.execute(f"CREATE DATABASE IF NOT EXISTS {data['database']}")
    conn.commit()

    print(f"Database '{data['database']}' is ready")
    cur.close()
    conn.close()


table = data["table"]

cols = ", ".join(
    [f"{col} {data_type}" for col, data_type in data["columns"].items()]
)

print(cols)


def create_table():
    conn = db_connect()
    cur = conn.cursor()

    cur.execute(f"USE {data['database']}")
    cur.execute(f"CREATE TABLE IF NOT EXISTS {table} ({cols})")
    conn.commit()

    print(f"Table '{table}' is ready")
    


db_creation()
create_table()