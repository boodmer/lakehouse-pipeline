"""
Serving layer: Write aggregated metrics to PostgreSQL
"""

from pyspark.sql import SparkSession
from utils.logger import log_info, log_error
from utils.schema_registry import get_table_path, get_postgres_table

GOLD_TABLE = get_table_path("events_metrics")
SERVING_TABLE_NAME = get_postgres_table("events_metrics")


def run(spark: SparkSession) -> None:
    """
    Write metrics from Gold table to PostgreSQL.
    
    Args:
        spark: SparkSession instance
    """
    try:
        log_info(f"Starting Serving layer - pushing to PostgreSQL from {GOLD_TABLE}")
        
        # Read from Gold table
        df = spark.read.table(GOLD_TABLE)
        log_info(f"Successfully read {df.count()} records from Gold table")
        
        # PostgreSQL connection configuration
        postgres_config = {
            "url": "jdbc:postgresql://localhost:5432/lakehouse",
            "dbtable": SERVING_TABLE_NAME,
            "user": "postgres",
            "password": "postgres",
            "driver": "org.postgresql.Driver",
        }
        
        # Write to PostgreSQL
        df.write \
            .format("jdbc") \
            .options(**postgres_config) \
            .mode("overwrite") \
            .save()
        
        log_info(f"Successfully wrote {df.count()} records to PostgreSQL table: {SERVING_TABLE_NAME}")
        
    except Exception as e:
        log_error(f"Error in Serving layer write to PostgreSQL: {str(e)}")
        raise
