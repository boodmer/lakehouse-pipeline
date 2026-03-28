# Lakehouse Pipeline (PySpark + Iceberg + MinIO + Prefect)

A clean, production-ready **lakehouse pipeline** using **Medallion Architecture (Bronze → Silver → Gold)** with **incremental processing and checkpointing**.

---

## 🚀 Stack

* **PySpark** — distributed processing
* **Apache Iceberg** — table format (ACID, schema evolution)
* **MinIO (S3)** — object storage
* **PostgreSQL** — serving layer
* **Prefect 2.x** — orchestration
* **Spark Cluster** — execution (`spark://spark-master:7077`)

---

## 🧱 Architecture

```id="arch2"
Prefect Server
        ↓
Prefect Worker
        ↓
PySpark (connects to Spark cluster)
        ↓
Iceberg Tables (MinIO)
        ↓
PostgreSQL
```

---

## 📁 Project Structure

```id="struct2"
lakehouse-pipeline/
│
├── configs/
├── utils/
│   ├── spark_session.py
│   ├── schema_registry.py
│   ├── checkpoint.py        ← incremental logic
│   └── logger.py
│
├── jobs/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   └── serving/
│
├── flows/
│   └── lakehouse_flow.py
│
├── requirements.txt
└── README.md
```

---

## 🧠 Medallion Architecture

### 🥉 Bronze

* Raw ingestion from MinIO
* Incremental load using checkpoint
* Append-only

### 🥈 Silver

* Deduplication
* Filtering invalid records
* Incremental processing

### 🥇 Gold

* Aggregations
* Business metrics
* Incremental updates

### 📦 Serving

* Load Gold data into PostgreSQL

---

## 🔄 Incremental Processing

The pipeline uses **checkpoint-based incremental loading**.

### How it works

```id="inc1"
1. Read checkpoint (last processed timestamp)
2. Filter new data (timestamp > last_value)
3. Process only new records
4. Append to Iceberg table
5. Update checkpoint
```

---

## 📍 Checkpoint Storage

```id="inc2"
s3a://lakehouse/checkpoints/<table_name>/
```

Each table maintains its own checkpoint.

---

## ⚙️ Requirements for Incremental

* Data must contain a **timestamp column**
* Timestamp must be **monotonically increasing**
* No late-arriving data handling (basic model)

---

## ⚙️ Configuration

### Spark Cluster

```text id="cfg1"
spark://spark-master:7077
```

### MinIO

```text id="cfg2"
http://minio:9000
```

### Iceberg

```text id="cfg3"
catalog: my_catalog
warehouse: s3a://lakehouse/warehouse
```

---

## ▶️ Running Jobs (Standalone)

```bash id="run1"
python jobs/bronze/ingest_raw.py
python jobs/silver/transform_clean.py
python jobs/gold/aggregate_metrics.py
python jobs/serving/push_to_postgres.py
```

---

## 🔄 Prefect Orchestration

### Start services

```bash id="pf1"
prefect server start
prefect worker start
```

---

### Deploy flow

```bash id="pf2"
prefect deployment build flows/lakehouse_flow.py:lakehouse_flow -n prod
prefect deployment apply lakehouse_flow-deployment.yaml
```

---

### Run pipeline

```bash id="pf3"
prefect deployment run lakehouse_flow/prod
```

---

## 🧠 How Prefect Works

```id="pf4"
Server → schedules job
Worker → executes flow
Flow → runs Spark jobs
Spark → processes data
```

---

## 📦 Installation

```bash id="inst1"
pip install -r requirements.txt
```

---

## ⚠️ Compatibility

```text id="compat1"
Python 3.8
Prefect 2.x (NOT 3.x)
```

```txt id="compat2"
prefect>=2.14,<3.0
```

---

## ⚠️ Limitations (current design)

* No support for updates/deletes (append-only)
* No late data handling
* No deduplication across batches
* No CDC (Change Data Capture)

---

## 🔥 Future Improvements

* Iceberg MERGE (true upsert)
* CDC ingestion (Debezium / Kafka)
* Watermarking & late data handling
* Data quality checks
* Partition tuning & compaction
* Dockerized Prefect worker

---

## ✅ Summary

This pipeline provides:

* Medallion architecture (Bronze/Silver/Gold)
* Prefect-based orchestration
* Spark cluster execution
* Incremental processing with checkpoints
* Iceberg-based lakehouse storage

---
