import os
from pyspark.sql import SparkSession

def get_spark():
    os.environ["PYSPARK_PYTHON"] = r"C:\Users\G15\AppData\Local\Programs\Python\Python310\python.exe"
    os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\G15\AppData\Local\Programs\Python\Python310\python.exe"

    # 🔴 STOP old Spark session if exists
    try:
        SparkSession.builder.getOrCreate().stop()
    except:
        pass

    spark = (
        SparkSession.builder
        .appName("Product Sentiment Analysis")
        .master("local[1]")
        .config("spark.ui.enabled", "true")
        .config("spark.ui.port", "4050")
        .config("spark.sql.shuffle.partitions", "1")
        .getOrCreate()
    )

    return spark
