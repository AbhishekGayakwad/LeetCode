from pyspark import SparkContext
from pyspark.sql import SparkSession


spark = SparkSession.builder.appName("Rdd_1").getOrCreate()

sc = spark.sparkContext

data =  [10, 20, 30, 40, 50]

rdd = sc.parallelize(data)
rdd1 = rdd.map(lambda x: x * 2)

result = rdd1.collect()

print(result)
