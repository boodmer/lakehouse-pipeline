"""
Silver layer: Data cleaning and deduplication
Read from Bronze, remove duplicates, and filter nulls
"""

from pyspark.sql import SparkSession
from utils.logger import log_info, log_error
from utils.schema_registry import get_table_path

BRONZE_TABLE = get_table_path("events_raw")
SILVER_TABLE = get_table_path("events_cleaned")


def run(spark: SparkSession) -> None:
    """
    Clean and deduplicate data from Bronze table.
    
    Args:
        spark: SparkSession instance
    """
    try:
        log_info(f"Starting Silver layer transformation from {BRONZE_TABLE}")
        
        # Read from Bronze table
        df = spark.read.table(BRONZE_TABLE)
        log_info(f"Successfully read {df.count()} records from Bronze table")
        
        # Drop duplicates
        df = df.dropDuplicates()
        log_info(f"After deduplication: {df.count()} records")
        
        # Filter rows where id is not null
        df = df.filter(df.id.isNotNull())
        log_info(f"After filtering null IDs: {df.count()} records")
        
        # Write to Iceberg Silver table
        df.writeTo(SILVER_TABLE) \
            .using("iceberg") \
            .mode("overwrite") \
            .saveAsTable(SILVER_TABLE)
        
        log_info(f"Successfully wrote data to Silver table: {SILVER_TABLE}")
        
    except Exception as e:
        log_error(f"Error in Silver layer transformation: {str(e)}")
        raise
