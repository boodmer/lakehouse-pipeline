"""
Gold layer: Business metrics aggregation
Read from Silver and create aggregated metrics
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import count
from utils.logger import log_info, log_error
from utils.schema_registry import get_table_path

SILVER_TABLE = get_table_path("events_cleaned")
GOLD_TABLE = get_table_path("events_metrics")


def run(spark: SparkSession) -> None:
    """
    Aggregate metrics from Silver table.
    
    Args:
        spark: SparkSession instance
    """
    try:
        log_info(f"Starting Gold layer aggregation from {SILVER_TABLE}")
        
        # Read from Silver table
        df = spark.read.table(SILVER_TABLE)
        log_info(f"Successfully read {df.count()} records from Silver table")
        
        # Group by event_date and count records
        df_aggregated = df.groupBy("event_date") \
            .agg(count("*").alias("total")) \
            .select("event_date", "total")
        
        log_info(f"Successfully aggregated into {df_aggregated.count()} metric records")
        
        # Write to Iceberg Gold table
        df_aggregated.writeTo(GOLD_TABLE) \
            .using("iceberg") \
            .mode("overwrite") \
            .saveAsTable(GOLD_TABLE)
        
        log_info(f"Successfully wrote metrics to Gold table: {GOLD_TABLE}")
        
    except Exception as e:
        log_error(f"Error in Gold layer aggregation: {str(e)}")
        raise
