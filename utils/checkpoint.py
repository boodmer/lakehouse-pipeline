import json
from pyspark.sql import functions as F


def load_checkpoint(spark, path):
    try:
        df = spark.read.json(path)
        return df.collect()[0].asDict()
    except Exception:
        return None


def save_checkpoint(df, path, column):
    max_value = df.agg(F.max(column)).collect()[0][0]

    if max_value is None:
        return

    data = [{"last_value": str(max_value)}]

    spark = df.sparkSession
    spark.createDataFrame(data).write.mode("overwrite").json(path)