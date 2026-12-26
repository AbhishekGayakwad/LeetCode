from pyspark.sql.functions import col,sum,max
from pyspark.sql import SparkSession

# from Spark.Dataframe_2 import schema

spark = SparkSession.Builder().appName("duplicate").master("local[1]") \
    .getOrCreate()

sales = [("Laptop", 50000),
    ("Mobile", 20000),
    ("Laptop", 30000),
    ("Tablet", 15000),
    ("Mobile", 10000),
    ("Laptop", 20000)
]

schema=['Item','Price']

sales_df = spark.createDataFrame(sales,schema)

sales_df_aggregated= sales_df.groupBy(col("Item")) \
    .agg(sum(col("Price")).alias("total"))


highestProduct = sales_df_aggregated.orderBy(col("total").desc()).limit(1)
# print(sales_df_aggregated.show())
print(highestProduct.show())

# for product, amount in sales:
#     if product in result:
#         result[product]+=amount
#     else:
#         result[product]=amount

# print(result)
