"""
Spark session creation and configuration
"""

from pyspark.sql import SparkSession
from configs.spark_config import SPARK_CONFIG
from configs.iceberg_config import ICEBERG_CONFIG
from configs.minio_config import MINIO_CONFIG


def get_spark(**config_overrides) -> SparkSession:
    """
    Create and configure Spark session with Iceberg and MinIO support.
    
    Args:
        **config_overrides: Additional configuration options to override defaults
    
    Returns:
        SparkSession: Configured Spark session
    """
    # Merge all configurations with overrides
    all_config = {**SPARK_CONFIG, **ICEBERG_CONFIG, **MINIO_CONFIG, **config_overrides}
    
    # Create SparkSession
    spark = SparkSession.builder
    
    for key, value in all_config.items():
        spark = spark.config(key, value)
    
    spark = spark.getOrCreate()
    
    return spark
