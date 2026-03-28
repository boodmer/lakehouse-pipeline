"""
Spark configuration settings
"""

import os

# Spark Master URL - read from environment variable
# Options: "local[*]" (single machine), "spark://master:7077" (standalone), "yarn", "k8s://..."
SPARK_MASTER = os.getenv("SPARK_MASTER", "local[*]")

# Shuffle settings
SHUFFLE_PARTITIONS = 200

# JAR files for Iceberg and MinIO
ICEBERG_JARS = [
    "org.apache.iceberg:iceberg-spark-runtime-3.3_2.12:1.3.1",
]

MINIO_JARS = [
    "org.apache.hadoop:hadoop-aws:3.3.4",
    "com.amazonaws:aws-java-sdk-bundle:1.12.261",
]

POSTGRES_JARS = [
    "org.postgresql:postgresql:42.6.0",
]

ALL_JARS = ICEBERG_JARS + MINIO_JARS + POSTGRES_JARS

SPARK_CONFIG = {
    "spark.master": SPARK_MASTER,
    "spark.sql.shuffle.partitions": SHUFFLE_PARTITIONS,
    "spark.jars.packages": ",".join(ALL_JARS),
}
