from pyspark import SparkContext
from pyspark.sql import SparkSession


spark = SparkSession.builder.appName("Rdd_1").master("local[2]").getOrCreate()

sc = spark.sparkContext
rdd = sc.parallelize([("B",20),("C",30),("D",40),("B",50),])
rdd1 = rdd.map(lambda x: (x[0],(x[1],1)))
rdd2 = rdd1.reduceByKey(lambda x,y:(x[0]+y[0],x[1]+y[1]))
rdd3 = rdd2.map(lambda x: (x[0],x[1][0]/x[1][1]))
result = rdd3.collect()

print(result)
