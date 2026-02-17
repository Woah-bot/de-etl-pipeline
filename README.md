# Data Engineering Local Setup (Windows)

## Overview

This document explains how to set up a local Apache Spark environment on Windows for PySpark Data Engineering projects.

Technologies used:

- Python
- Apache Spark
- Java (JDK 17)
- PowerShell
- Windows Environment Variables

---

## Step 1 — Install Python

Verify Python is installed:

```
python --version
```

If not installed:

Download from:

https://python.org

---

## Step 2 — Install Apache Spark

Download Spark:

https://spark.apache.org/downloads/

Choose:

- Pre-built for Hadoop 3

Extract Spark to:

```
C:\spark\spark-4.1.1-bin-hadoop3
```

---

## Step 3 — Install Java (Required)

Spark requires a compatible Java version.

Supported:

- Java 17 (recommended)
- Java 21

Not supported:

- Java 8 (too old)
- Java 23+ (too new)

Download Java 17:

https://adoptium.net

Install using default settings.

---

## Step 4 — Configure Environment Variables

Open:

```
Edit the system environment variables
```

Click:

```
Environment Variables
```

---

### Add JAVA_HOME

Create a new System Variable:

```
Name: JAVA_HOME
Value: C:\Program Files\Eclipse Adoptium\jdk-17.x.x
```

(Use your actual installed folder name.)

---

### Update PATH

Add the following entries to System PATH:

```
%JAVA_HOME%\bin
C:\spark\spark-4.1.1-bin-hadoop3\bin
C:\spark\spark-4.1.1-bin-hadoop3\sbin
```

Make sure `%JAVA_HOME%\bin` appears before other Java paths.

---

## Step 5 — Configure PySpark Python

Run in PowerShell:

```
setx PYSPARK_PYTHON "python"
setx PYSPARK_DRIVER_PYTHON "python"
```

---

## Step 6 — Restart Environment

Close:

- VS Code
- PowerShell
- All terminals

Reopen VS Code.

---

## Step 7 — Verify Installation

Check Java:

```
java -version
```

Expected:

```
17.x.x
```

Check Spark:

```
spark-submit --version
```

Expected:

```
Spark 4.x
```

---

## Notes

- Use PowerShell or CMD to run Spark commands.
- Git Bash may cause issues with Spark scripts on Windows.

---

## Lessons Learned

- Version compatibility between Spark and Java is important.
- Environment variables control tool behavior.
- Restart terminals after modifying environment variables.
