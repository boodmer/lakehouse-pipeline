from utils.spark_session import get_spark
from utils.schema_registry import get_table_path, get_source, get_checkpoint_path
from utils.checkpoint import load_checkpoint, save_checkpoint
from pyspark.sql.functions import col

def run(spark):
    table = "events_raw"
    checkpoint_path = get_checkpoint_path(table)

    df = spark.read.option("header", True).csv(get_source(table))

    checkpoint = load_checkpoint(spark, checkpoint_path)

    if checkpoint:
        last_value = checkpoint["last_value"]
        df = df.filter(col("timestamp") > last_value)

    if df.rdd.isEmpty():
        print("No new data")
        return

    df.writeTo(get_table_path(table)) \
      .using("iceberg") \
      .append()

    save_checkpoint(df, checkpoint_path, "timestamp")


if __name__ == "__main__":
    spark = get_spark()
    run(spark)