# 🚀 Data Engineering ETL Pipeline (PySpark)

## Overview

This project demonstrates a local Data Engineering workflow using Apache Spark and PySpark to simulate a real-world ETL pipeline.

The pipeline generates application event logs, ingests raw data, and transforms it into structured datasets stored as partitioned Parquet files.

The goal of this project is to practice:

- Data ingestion pipelines
- PySpark transformations
- Local data lake architecture
- Environment configuration and dependency management
- ETL workflow design

---

## 🧱 Architecture Overview

Local Data Lake Structure:

```
project-root/
│
├── data/
│   ├── raw/        # Ingested raw event logs
│   ├── processed/  # Transformed intermediate data
│   └── curated/    # Final analytics-ready data
│
├── src/
│   ├── 01_generate_data.py
│   └── 02_ingest_raw.py
│
├── sql/
└── README.md
```

---

## ⚙️ Technology Stack

- Python
- PySpark
- Apache Spark
- Java (JDK 17)
- Windows PowerShell
- Git / GitHub

---

## 🔄 ETL Workflow

### Step 1 — Data Generation

Simulates application event logs such as:

- user interactions
- application events
- timestamps
- metadata

Script:

```
src/01_generate_data.py
```

Output:

```
data/raw/
```

---

### Step 2 — Data Ingestion

PySpark reads raw files and performs:

- Schema inference
- Data transformation
- Structured processing

Script:

```
src/02_ingest_raw.py
```

Output:

```
data/processed/
```

---

### Step 3 — Data Curation

Final datasets are written as:

- Partitioned Parquet files
- Optimized for analytics queries

Output:

```
data/curated/
```

---

## 🖥️ Local Environment Setup (Windows)

### Install Python

Verify:

```
python --version
```

---

### Install Apache Spark

Download:

https://spark.apache.org/downloads/

Extract to:

```
C:\spark\spark-4.1.1-bin-hadoop3
```

---

### Install Java (Required)

Spark requires:

- Java 17 (recommended)

Download:

https://adoptium.net

---

### Configure Environment Variables

#### JAVA_HOME

```
JAVA_HOME = C:\Program Files\Eclipse Adoptium\jdk-17.x.x
```

#### PATH additions

```
%JAVA_HOME%\bin
C:\spark\spark-4.1.1-bin-hadoop3\bin
C:\spark\spark-4.1.1-bin-hadoop3\sbin
```

---

### Configure PySpark Python

```
setx PYSPARK_PYTHON "python"
setx PYSPARK_DRIVER_PYTHON "python"
```

Restart VS Code after setting environment variables.

---

## ✅ Verify Setup

```
java -version
spark-submit --version
```

---

## ▶️ Running the Pipeline

Generate test data:

```
python src\01_generate_data.py
```

Run Spark ingestion:

```
spark-submit src\02_ingest_raw.py
```

---

## 🧠 Engineering Notes

- Java version compatibility is critical for Spark.
- Environment variables control runtime behavior.
- Spark scripts work best in PowerShell on Windows.
- Version mismatches are a common real-world debugging scenario.

---

## 🎯 Project Goals

- Practice building ETL pipelines with Spark
- Understand local data lake design
- Learn dependency and environment management
- Develop production-style project structure

