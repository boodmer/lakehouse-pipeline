"""
Iceberg catalog configuration
"""

import os

CATALOG_NAME = "lakehouse"

# Iceberg server configuration (REST catalog)
ICEBERG_REST_URL = os.getenv("ICEBERG_REST_URL", "http://localhost:8181")

# Fallback: Local warehouse path (for non-REST setups)
WAREHOUSE_PATH = os.getenv("WAREHOUSE_PATH", "s3a://lakehouse/warehouse")

# Iceberg catalog configuration for Spark
ICEBERG_CONFIG = {
    # REST Catalog (preferred - connects to Iceberg server)
    "spark.sql.catalog.lakehouse": "org.apache.iceberg.spark.SparkCatalog",
    "spark.sql.catalog.lakehouse.type": "rest",
    "spark.sql.catalog.lakehouse.uri": ICEBERG_REST_URL,
    
    # Iceberg extensions
    "spark.sql.extensions": "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
    "spark.sql.catalog.spark_catalog": "org.apache.iceberg.spark.SparkSessionCatalog",
    "spark.sql.catalog.spark_catalog.type": "hive",
}
