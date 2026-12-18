import logging
import time

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg
from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("spark_app.log", encoding="utf-8")
    ]
)

logger = logging.getLogger("Rdd_1")

spark = None
start_time = time.perf_counter()

try:
    logger.info("Starting Spark application")

    # Create SparkSession
    spark = SparkSession.builder \
        .appName("Rdd_1") \
        .master("local[2]") \
        .config("spark.sql.shuffle.partitions", "2") \
        .config("spark.sql.adaptive.enabled", "false") \
        .getOrCreate()
    print(spark.sparkContext.uiWebUrl)
    spark.sparkContext.setLogLevel("ERROR")

    logger.info("SparkSession created successfully")

    # Define schema
    schema = StructType([
        StructField("name", StringType(), False),
        StructField("age", IntegerType(), False)
    ])

    logger.info("Schema defined successfully")

    # Input data
    data = [
        ("Bob", 20),
        ("Chase", 30),
        ("Doom", 40),
        ("Bob", 50)
    ]

    logger.info("Input records: %d", len(data))

    # Create DataFrame
    logger.info("Creating DataFrame")

    df = spark.createDataFrame(data, schema)

    logger.info("DataFrame created successfully")

    # Aggregation
    logger.info("Starting average age calculation")

    df1 = df.groupBy("name").agg(
        avg(col("age")).alias("avg_age")
    )

    # Display results
    df1.show()
    print(df1.explain("formatted"))

    logger.info("Average age calculated successfully")
    input("Inspect DAG in Spark UI, then press Enter...")

except Exception:
    logger.exception("Spark application failed")
    raise

finally:
    if spark is not None:
        # Keep the application open to inspect Spark UI

        logger.info("Stopping SparkSession")
        spark.stop()
        logger.info("SparkSession stopped successfully")

    elapsed_time = time.perf_counter() - start_time

    logger.info(
        "Total execution time: %.2f seconds",
        elapsed_time
    )