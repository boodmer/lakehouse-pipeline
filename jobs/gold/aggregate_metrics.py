from utils.spark_session import get_spark
from pyspark.sql.functions import count, col
from utils.schema_registry import get_table_path, get_checkpoint_path
from utils.checkpoint import load_checkpoint, save_checkpoint

def run(spark):
    table = "events_metrics"
    source = "events_cleaned"

    checkpoint_path = get_checkpoint_path(table)

    df = spark.read.table(get_table_path(source))

    checkpoint = load_checkpoint(spark, checkpoint_path)

    if checkpoint:
        df = df.filter(col("timestamp") > checkpoint["last_value"])

    if df.rdd.isEmpty():
        print("No new data")
        return

    agg = df.groupBy("event_date").agg(count("*").alias("total"))

    agg.writeTo(get_table_path(table)) \
        .using("iceberg") \
        .append()

    save_checkpoint(df, checkpoint_path, "timestamp")


if __name__ == "__main__":
    spark = get_spark()
    run(spark)