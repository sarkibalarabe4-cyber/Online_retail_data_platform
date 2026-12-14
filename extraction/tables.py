FULL_LOAD_TABLES = [
    "categories",
    "products"
]

INCREMENTAL_TABLES = [
    "customers",
    "addresses",
    "orders",
    "payments"
]

CHUNKED_TABLES = [
    "order_items"
]

ALL_TABLES = (
    FULL_LOAD_TABLES
    + INCREMENTAL_TABLES
    + CHUNKED_TABLES
)
