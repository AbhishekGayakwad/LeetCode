from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window
from pyspark.sql.types import (
    StructType, StructField, StringType, IntegerType, TimestampType
)

spark = (
    SparkSession.builder
    .appName("PySparkPractice")
    .config("spark.sql.shuffle.partitions", "8")
    .getOrCreate()
)

# 1. Orders dataset (note: string timestamps, duplicates, nulls, bad amounts)
orders_raw = [
    ("ORD-1", "C-10", "Mumbai", "2026-12-01 09:15:00", "1200", "PAID"),
    ("ORD-1", "C-10", "Mumbai", "2026-12-01 09:15:00", "1200", "PAID"),
    ("ORD-1", "C-10", "Mumbai", "2026-12-01 10:05:00", "1200", "REFUNDED"),
    ("ORD-2", "C-11", "Pune",   "2026-12-01 11:00:00", "abc",  "PAID"),
    ("ORD-3", "C-10", "Mumbai", "2026-12-02 14:20:00", "4500", "PAID"),
    ("ORD-4", "C-12", "Bengaluru", None,                "800",  "PENDING"),
    ("ORD-5", "C-13", "Delhi",  "2026-12-03 08:30:00", "-50",  "PAID"),
]

orders_schema = StructType([
    StructField("order_id", StringType(), False),
    StructField("customer_id", StringType(), True),
    StructField("city", StringType(), True),
    StructField("event_ts_str", StringType(), True),
    StructField("amount_str", StringType(), True),
    StructField("status", StringType(), True),
])
orders_df = spark.createDataFrame(orders_raw, schema=orders_schema)
cleaned_df = orders_df.withColumn("amount",col("amount_str").try_cast(IntegerType())) \
    .withColumn("event_ts",col("event_ts_str").try_cast(TimestampType())) \
    .withColumn("is_corrupt_amount",when(col("amount_str").isNotNull() & col("amount").isNull(),lit(True)) \
    .otherwise(lit(False))).drop(col("amount_str"))

# dropDuplicateDf = cleaned_df.select("order_id","event_ts","status").dropDuplicates(["order_id","event_ts","status"])
window_spec = Window.partitionBy("order_id").orderBy(col("event_ts").desc())
dropDuplicateDf = cleaned_df.withColumn("rn",row_number().over(window_spec)).filter(col("rn")==1).drop("rn")


print(dropDuplicateDf.explain())



# print(cleaned_df.printSchema())
# print(cleaned_df.show())
# 2. Customers dataset (for enrichment & drift checks)
customers_df = spark.createDataFrame(
    [
        ("C-10", "GOLD", "2025-01-10"),
        ("C-11", "SILVER", "2026-02-15"),
        ("C-12", "BRONZE", "2026-11-01"),
    ],
    ["customer_id", "tier", "joined_date"],
)
