import csv
import os
import logging


def save_to_csv(table_name, columns, records):
    try:
        os.makedirs("data", exist_ok=True)

        file_path = f"data/{table_name}.csv"

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(records)

        logging.info(
            "Saved %s records to %s.",
            len(records),
            file_path
        )

        print(f"Saved {len(records)} records to {file_path}.")
        return True

    except Exception as error:
        logging.error("CSV saving failed for %s: %s", table_name, error)
        print(f"Could not save {table_name}.")
        return False
