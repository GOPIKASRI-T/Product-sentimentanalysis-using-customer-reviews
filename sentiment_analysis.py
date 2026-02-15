import time
import pandas as pd
from pyspark.sql.functions import col, lower, regexp_replace
from start_spark import get_spark

def run_sentiment_analysis():
    spark = get_spark()

    pdf = pd.read_excel("dataset/reviews.xlsx")
    sdf = spark.createDataFrame(pdf)

    sdf = sdf.withColumn(
        "clean_review",
        lower(regexp_replace(col("ReviewText"), r"[^a-zA-Z\s]", ""))
    )

    total = sdf.count()

    print("🚀 Spark job completed")
    print("🌐 Spark UI will stay alive for 60 seconds")
    print("👉 Open http://localhost:4050")

    # KEEP SPARK ALIVE
    time.sleep(60)

    return total
