import logging
import sys
import time

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType
from pyspark.sql.functions import count

# if __name__ == "__main__":
#     if len(sys.argv) != 2:
#         print("Usage:mnmcount <file>", file=sys.stderr)
#         sys.exit(1)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s |  %(name)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("mnmcount.log", encoding="utf-8")
        ]
)
logger = logging.getLogger("mnmcount")
spark = None
start_time = time.perf_counter()

try:
    logger.info("Starting Spark application")

    spark = SparkSession.builder .appName("mnmcount").master("local[*]").getOrCreate()
    print(spark.sparkContext.uiWebUrl)
    spark.sparkContext.setLogLevel("ERROR")
    logger.info("SparkSession created successfully")
    mnm_file = "C:\\Users\\Abhishek\\Downloads\\mnm_dataset.csv"
    schema = StructType([
            StructField("State", StringType(), True),
            StructField("Color", StringType(), True),
            StructField("Count", StringType(), True),
    ])


    logger.info("Schema defined successfully")


    mnm_df = spark.read.csv(mnm_file, header=True, schema=schema)
    logger.info("DataFrame created successfully from %s" % mnm_file)

    logger.info("Starting count")

    count_df = mnm_df.select("State", "Color", "Count").groupBy("State", "Color").agg(count("Count").alias("Total")).orderBy("Total",ascending=False)

    print("total Rows = %d" % count_df.count())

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