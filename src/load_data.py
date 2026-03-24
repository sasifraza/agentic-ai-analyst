import pandas as pd
import sqlite3


def clean_columns(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )
    return df


def load_csv_to_sqlite(
    csv_path: str = "data/online_retail.csv",
    db_path: str = "database/retail.db",
    table_name: str = "retail"
):
    df = pd.read_csv(csv_path, encoding="ISO-8859-1")
    df = clean_columns(df)

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

    print(f"Loaded {len(df)} rows into {db_path} table={table_name}")


if __name__ == "__main__":
    load_csv_to_sqlite()