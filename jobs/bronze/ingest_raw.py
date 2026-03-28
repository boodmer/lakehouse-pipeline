"""
Bronze layer: Raw data ingestion
Read CSV from S3 and write to Iceberg Bronze table
"""

from pyspark.sql import SparkSession
from utils.logger import log_info, log_error
from utils.schema_registry import get_table_path, get_source

BRONZE_TABLE = get_table_path("events_raw")
RAW_CSV_PATH = get_source("events_raw")


def run(spark: SparkSession) -> None:
    """
    Ingest raw CSV data from S3 and write to Iceberg Bronze table.
    
    Args:
        spark: SparkSession instance
    """
    try:
        log_info(f"Starting Bronze layer ingestion from {RAW_CSV_PATH}")
        
        # Read CSV from S3
        df = spark.read \
            .option("header", "true") \
            .option("inferSchema", "true") \
            .csv(RAW_CSV_PATH)
        
        log_info(f"Successfully read {df.count()} records from {RAW_CSV_PATH}")
        
        # Write to Iceberg Bronze table
        df.writeTo(BRONZE_TABLE) \
            .using("iceberg") \
            .mode("overwrite") \
            .saveAsTable(BRONZE_TABLE)
        
        log_info(f"Successfully wrote data to Bronze table: {BRONZE_TABLE}")
        
    except Exception as e:
        log_error(f"Error in Bronze layer ingestion: {str(e)}")
        raise
