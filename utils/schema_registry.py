"""
Centralized table registry for lakehouse
- Medallion-aware (bronze / silver / gold)
- Domain-based (scales across datasets)
- Simple but production-ready
"""

CHECKPOINT_BASE = "s3a://lakehouse/checkpoints"


def get_checkpoint_path(table_key: str):
    return f"{CHECKPOINT_BASE}/{table_key}/"

CATALOG = "my_catalog"

TABLES = {

    # ======================
    # EVENTS DOMAIN
    # ======================

    "events_raw": {
        "domain": "events",
        "layer": "bronze",

        "database": "bronze",
        "table": "events_raw",

        "source": "s3a://lakehouse/raw/events/",

        "schema": [
            ("id", "string"),
            ("event_date", "string"),
            ("event_type", "string"),
            ("value", "double"),
            ("timestamp", "long"),
        ],

        "partition_by": ["event_date"],
    },

    "events_cleaned": {
        "domain": "events",
        "layer": "silver",

        "database": "silver",
        "table": "events_cleaned",

        "schema": [
            ("id", "string"),
            ("event_date", "string"),
            ("event_type", "string"),
            ("value", "double"),
            ("timestamp", "long"),
        ],

        "partition_by": ["event_date"],
    },

    "events_metrics": {
        "domain": "events",
        "layer": "gold",

        "database": "gold",
        "table": "events_metrics",

        "schema": [
            ("event_date", "string"),
            ("total", "long"),
        ],

        "partition_by": ["event_date"],

        # Serving layer (Postgres)
        "postgres_table": "events_metrics",
    },
}


# ======================
# Helper Functions
# ======================

def get_table(table_key: str) -> dict:
    """Return full table config"""
    if table_key not in TABLES:
        raise ValueError(f"Table '{table_key}' not found in registry")
    return TABLES[table_key]


def get_table_path(table_key: str) -> str:
    """Return full Iceberg table path"""
    t = get_table(table_key)
    return f"{CATALOG}.{t['database']}.{t['table']}"


def get_source(table_key: str) -> str:
    """Return source path (for bronze)"""
    return get_table(table_key).get("source")


def get_partition_cols(table_key: str):
    """Return partition columns"""
    return get_table(table_key).get("partition_by", [])


def get_postgres_table(table_key: str):
    """Return Postgres table name (for serving layer)"""
    return get_table(table_key).get("postgres_table")