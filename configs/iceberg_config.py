"""
Iceberg catalog configuration
"""

CATALOG_NAME = "lakehouse"
WAREHOUSE_PATH = "s3a://lakehouse/warehouse"

# Iceberg catalog configuration for Spark
ICEBERG_CONFIG = {
    "spark.sql.catalog.lakehouse": "org.apache.iceberg.spark.SparkCatalog",
    "spark.sql.catalog.lakehouse.type": "hadoop",
    "spark.sql.catalog.lakehouse.warehouse": WAREHOUSE_PATH,
    "spark.sql.extensions": "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
    "spark.sql.catalog.spark_catalog": "org.apache.iceberg.spark.SparkSessionCatalog",
    "spark.sql.catalog.spark_catalog.type": "hive",
}
