from pyspark import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Rdd_1").master("local[2]").getOrCreate()

# sc = spark.sparkContext

data =  [(10,), (20,), (30,), (40,), (50,)]

df = spark.createDataFrame(data, ["id"])
df1 = df.select((col("id") * 2).alias("new_col"))
result = df1.show()

print(result)
