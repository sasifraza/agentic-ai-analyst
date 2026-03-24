import sqlite3
import pandas as pd


def run_query(sql_query: str, db_path: str = "database/retail.db"):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query(sql_query, conn)
    conn.close()
    return df