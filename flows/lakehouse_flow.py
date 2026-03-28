from prefect import flow, task

from jobs.bronze.ingest_raw import run as bronze_run
from jobs.silver.transform_clean import run as silver_run
from jobs.gold.aggregate_metrics import run as gold_run
from jobs.serving.push_to_postgres import run as serve_run

from utils.spark_session import get_spark


@task
def bronze():
    spark = get_spark()
    bronze_run(spark)


@task
def silver():
    spark = get_spark()
    silver_run(spark)


@task
def gold():
    spark = get_spark()
    gold_run(spark)


@task
def serve():
    spark = get_spark()
    serve_run(spark)


@flow(name="lakehouse-pipeline")
def lakehouse_flow():
    b = bronze()
    s = silver(wait_for=[b])
    g = gold(wait_for=[s])
    serve(wait_for=[g])


if __name__ == "__main__":
    lakehouse_flow()