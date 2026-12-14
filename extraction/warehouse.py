import os
import logging
import pg8000
from dotenv import load_dotenv

load_dotenv()


def connect_to_warehouse():
    try:
        connection = pg8000.connect(
            host=os.getenv("WAREHOUSE_HOST"),
            database=os.getenv("WAREHOUSE_DATABASE"),
            user=os.getenv("WAREHOUSE_USER"),
            password=os.getenv("WAREHOUSE_PASSWORD"),
            port=int(os.getenv("WAREHOUSE_PORT", 5432)),
            ssl_context=True
        )

        logging.info("Warehouse database connected successfully.")
        print("Warehouse database connected successfully!")

        return connection

    except Exception as error:
        logging.error("Warehouse connection failed: %s", error)
        print("Warehouse connection failed.")
        return None


if __name__ == "__main__":
    print("Warehouse connection module is ready.")
