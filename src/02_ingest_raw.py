from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("ETL-Pipeline").getOrCreate()

df = spark.read.csv(
    "data/raw/app_events.csv",
    header=True,
    inferSchema=True
)

df.show()

df.write.mode("overwrite").parquet(
    "data/processed/app_events_parquet"
)

spark.stop()