# Lakehouse Pipeline (PySpark + Iceberg + MinIO + Prefect)

A clean, minimal, and production-ready **lakehouse pipeline** using **Medallion Architecture (Bronze → Silver → Gold)**.

---

## 🚀 Stack

* **PySpark** — data processing
* **Apache Iceberg** — table format (ACID, schema evolution)
* **MinIO (S3)** — object storage
* **PostgreSQL** — serving layer
* **Prefect 2.x** — orchestration
* **Spark Cluster** — execution (`spark://spark-master:7077`)

---

## 🧱 Architecture

```id="arch1"
Prefect Server (UI / Scheduler)
        ↓
Prefect Worker (runs your code)
        ↓
PySpark (connects to Spark cluster)
        ↓
Iceberg Tables on MinIO
        ↓
PostgreSQL (serving)
```

---

## 📁 Project Structure

```id="struct1"
lakehouse-pipeline/
│
├── configs/
│   ├── spark_config.py
│   ├── iceberg_config.py
│   └── minio_config.py
│
├── utils/
│   ├── spark_session.py
│   ├── schema_registry.py
│   └── logger.py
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
├── flows/
│   └── lakehouse_flow.py
│
├── requirements.txt
└── README.md
```

---

## 🧠 Medallion Layers

### 🥉 Bronze

* Raw ingestion from MinIO
* No transformations

### 🥈 Silver

* Deduplication
* Data cleaning
* Basic filtering

### 🥇 Gold

* Aggregations
* Business metrics

### 📦 Serving

* Load Gold data into PostgreSQL

---

## ⚙️ Configuration

### Spark Cluster

```text
spark://spark-master:7077
```

### MinIO

```text
http://minio:9000
access_key: minioadmin
secret_key: minioadmin
```

### Iceberg

```text
catalog: my_catalog
warehouse: s3a://lakehouse/warehouse
```

---

## 📊 Table Registry

All tables are defined in:

```text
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

## ▶️ Running Jobs (Standalone)

Each job can run independently:

```bash
python jobs/bronze/ingest_raw.py
python jobs/silver/transform_clean.py
python jobs/gold/aggregate_metrics.py
python jobs/serving/push_to_postgres.py
```

---

## 🔄 Prefect Orchestration

### 1. Start Prefect Server

```bash
prefect server start
```

---

### 2. Start Prefect Worker

```bash
prefect worker start
```

---

### 3. Deploy Flow

```bash
prefect deployment build flows/lakehouse_flow.py:lakehouse_flow -n prod
prefect deployment apply lakehouse_flow-deployment.yaml
```

---

### 4. Run Pipeline

```bash
prefect deployment run lakehouse_flow/prod
```

---

## 🧠 How Prefect Works

```id="prefect-flow"
Prefect Server (control plane)
        ↓
Worker polls for jobs
        ↓
Worker executes flow
        ↓
Flow runs Spark jobs
        ↓
Results stored in Iceberg / Postgres
```

* Server = orchestration & UI
* Worker = executes your code
* Spark = executes computation

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## ⚠️ Compatibility

* Python: **3.8**
* Prefect: **2.x only**

```txt
prefect>=2.14,<3.0
```

---

## ⚠️ Notes

* Current pipeline uses **full overwrite (`createOrReplace`)**
* Suitable for development / small workloads

---

## 🔥 Future Improvements

* Incremental processing (Iceberg MERGE INTO)
* Partition optimization
* Data validation layer
* Dockerized worker
* Prefect deployments with scheduling

---

## ✅ Summary

This project provides:

* Clean Medallion architecture
* Prefect-based orchestration
* Spark cluster execution
* Iceberg lakehouse storage
* Simple, scalable, production-ready structure

---
