from pyspark.sql import SparkSession, Window
from pyspark.sql.functions import col, row_number

transactions = [
    (101, "Laptop", 50000),
    (102, "Mobile", 20000),
    (101, "Laptop", 60000),
    (103, "Tablet", 15000),
    (102, "Mobile", 25000)
]

schem_cols = ["id","item","price"]
spark = SparkSession.Builder().appName("retainHighest").master("local[2]").getOrCreate()


transaction_df = spark.createDataFrame(transactions,schem_cols)

window_l = Window.partitionBy(col("id")).orderBy(col("price").desc())

df_result = transaction_df.withColumn("rn",row_number().over(window_l)).filter(col("rn")==1).drop("rn")

print(df_result.show())
print(df_result.explain(True))
