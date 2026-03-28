# Lakehouse Pipeline (PySpark + Iceberg + MinIO)

A simple, production-ready lakehouse pipeline using **Medallion Architecture (Bronze → Silver → Gold)** built with:

* PySpark
* Apache Iceberg
* MinIO (S3-compatible storage)
* PostgreSQL (serving layer)
* Airflow (orchestration)

---

## 🧱 Architecture

```
Raw Data → Bronze → Silver → Gold → Postgres
```

* **Bronze**: raw ingestion (no transformation)
* **Silver**: cleaned + deduplicated data
* **Gold**: aggregated, business-ready data
* **Serving**: pushed to PostgreSQL for analytics

---

## 📁 Project Structure

```
lakehouse-pipeline/
│
├── configs/
│   ├── spark_config.py
│   ├── iceberg_config.py
│   └── minio_config.py
│
├── jobs/
│   ├── bronze/
│   │   └── ingest_raw.py
│   ├── silver/
│   │   └── transform_clean.py
│   ├── gold/
│   │   └── aggregate_metrics.py
│   └── serving/
│       └── push_to_postgres.py
│
├── utils/
│   ├── spark_session.py
│   ├── schema_registry.py
│   └── logger.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuration

### MinIO

* Endpoint: `http://minio:9000`
* Access Key: `minioadmin`
* Secret Key: `minioadmin`

### Iceberg

* Catalog: `my_catalog`
* Warehouse: `s3a://lakehouse/warehouse`

---

## 📊 Table Registry

All tables are defined in:

```
utils/schema_registry.py
```

Example:

```python
"events_raw": {
    "database": "bronze",
    "table": "events_raw",
    "source": "s3a://lakehouse/raw/events/",
    "partition_by": ["event_date"]
}
```

---

## 🚀 Running Jobs

Each job is **standalone** and can be run independently:

```bash
python jobs/bronze/ingest_raw.py
python jobs/silver/transform_clean.py
python jobs/gold/aggregate_metrics.py
python jobs/serving/push_to_postgres.py
```

---

## 🔄 Airflow Integration

Use `BashOperator` to orchestrate:

```python
bronze >> silver >> gold >> serve
```

Each task simply runs:

```bash
python jobs/<layer>/<job>.py
```

---

## 🧠 Design Principles

* Simple and readable (no over-engineering)
* Each job = one responsibility
* Centralized configuration
* Domain-based table registry
* Airflow handles orchestration (not logic)

---

## 📦 Dependencies

Install:

```bash
pip install -r requirements.txt
```

---

## ⚠️ Notes

* Current mode uses `createOrReplace()` (full overwrite)
* Suitable for development and small workloads
* For production, consider:

  * incremental loads (MERGE INTO)
  * partition optimization
  * file compaction

---

## 🔥 Next Improvements (Optional)

* Incremental processing (Iceberg MERGE)
* Partition evolution
* Data validation layer
* Docker setup (Spark + MinIO + Postgres + Airflow)
* Monitoring & logging

---

## ✅ Summary

This project provides a **clean, minimal lakehouse pipeline** that is:

* Easy to understand
* Easy to extend
* Ready for orchestration with Airflow
* Built with modern data stack (Iceberg + S3 + Spark)

---
