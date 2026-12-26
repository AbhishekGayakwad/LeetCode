from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("WordCount").master("local[2]").getOrCreate()
sc = spark.sparkContext
data = [("this is my name"),("this is my computer"),("this is my python"),("This is my "
                                                                           ""
                                                                           ""
                                                                           "")]
rdd = sc.parallelize(data)
rdd1 = rdd.flatMap(lambda x: x.split()) \
    .map(lambda x:(x,1)) \
    .reduceByKey(lambda x,y: x+y).map(lambda x:(x[1],x[0])) \
    .sortByKey(ascending=True) \
    .map(lambda x:(x[0],x[1]))

print(rdd1.collect())