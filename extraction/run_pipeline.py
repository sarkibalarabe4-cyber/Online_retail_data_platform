import logging
import os
from extraction.extract import connect_to_source, extract_table
from extraction.save_csv import save_to_csv
from extraction.tables import ALL_TABLES

os.makedirs("logs", exist_ok=True)

def run_pipeline():
    logging.basicConfig(
        filename="logs/pipeline.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    connection = connect_to_source()

    if connection is None:
        print("Source connection failed.")
        return

    try:
        for table in ALL_TABLES:
            print(f"\nProcessing {table}...")
            columns, records = extract_table(connection, table)

            if columns is not None and records is not None:
                save_to_csv(table, columns, records)

    finally:
        connection.close()
        print("Source connection closed.")

if __name__ == "__main__":
    run_pipeline()
