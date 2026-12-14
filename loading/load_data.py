import csv
import logging
import os
import time
from extraction.warehouse import connect_to_warehouse

PRIMARY_KEYS = {
    "categories": "category_id",
    "products": "product_id",
    "customers": "customer_id",
    "addresses": "address_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id"
}

BATCH_SIZE = 50
MAX_RETRIES = 3

def load_table(connection, table_name):
    file_path = f"data/{table_name}.csv"

    if not os.path.exists(file_path):
        logging.error("CSV file not found: %s", file_path)
        print(f"Missing file: {file_path}")
        return False

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            columns = reader.fieldnames
            records = list(reader)

        if not columns or not records:
            print(f"No records to load for {table_name}.")
            return True

        target = f"stg_{table_name}"
        key = PRIMARY_KEYS[table_name]

        column_names = ", ".join(f'"{c}"' for c in columns)
        placeholders = ", ".join(["%s"] * len(columns))

        updates = ", ".join(
            f'"{c}" = EXCLUDED."{c}"'
            for c in columns if c != key
        )

        sql = f'''
            INSERT INTO staging."{target}" ({column_names})
            VALUES ({placeholders})
            ON CONFLICT ("{key}")
            DO UPDATE SET {updates}
        '''

        cursor = connection.cursor()

        for start in range(0, len(records), BATCH_SIZE):
            batch = records[start:start + BATCH_SIZE]

            values = [
                tuple(value if value != "" else None
                      for value in row.values())
                for row in batch
            ]

            for attempt in range(MAX_RETRIES):
                try:
                    cursor.executemany(sql, values)
                    connection.commit()
                    break
                except Exception:
                    connection.rollback()
                    if attempt == MAX_RETRIES - 1:
                        raise
                    time.sleep(2)

        cursor.close()

        logging.info("Loaded %s records into %s.", len(records), target)
        print(f"Loaded {len(records)} records into {target}.")
        return True

    except Exception as error:
        connection.rollback()
        logging.error("Loading failed for %s: %s", table_name, error)
        print(f"Loading failed for {table_name}.")
        return False


def run_loading():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/pipeline.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    connection = connect_to_warehouse()

    if connection is None:
        print("Warehouse connection failed.")
        return

    try:
        for table in PRIMARY_KEYS:
            load_table(connection, table)
    finally:
        connection.close()
        print("Warehouse connection closed.")


if __name__ == "__main__":
    run_loading()
