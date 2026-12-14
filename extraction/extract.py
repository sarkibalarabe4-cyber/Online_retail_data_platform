import os
import logging
import pg8000
from dotenv import load_dotenv

load_dotenv()

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def connect_to_source():
    try:
        connection = pg8000.connect(
            host=os.getenv("SOURCE_HOST"),
            database=os.getenv("SOURCE_DATABASE"),
            user=os.getenv("SOURCE_USER"),
            password=os.getenv("SOURCE_PASSWORD"),
            port=int(os.getenv("SOURCE_PORT", 5432))
        )

        logging.info("Source database connected successfully.")
        print("Source database connected successfully!")
        return connection

    except Exception as error:
        logging.error("Source connection failed: %s", error)
        print("Database connection failed.")
        return None


def extract_table(connection, table_name):
    try:
        cursor = connection.cursor()

        cursor.execute(
            f'SELECT * FROM shop."{table_name}"'
        )

        records = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        print(f"Extracted {len(records)} records from {table_name}.")
        logging.info(
            "Extracted %s records from %s.",
            len(records),
            table_name
        )

        cursor.close()
        return columns, records

    except Exception as error:
        logging.error(
            "Extraction failed for %s: %s",
            table_name,
            error
        )
        print(f"Extraction failed for {table_name}.")
        return None, None


if __name__ == "__main__":
    print("Retail extraction module is ready.")
