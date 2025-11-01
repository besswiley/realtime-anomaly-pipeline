from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, IntegerType
import joblib, json

schema = StructType([
    StructField("ts", StringType(), True),
    StructField("resp_time_ms", DoubleType(), True),
    StructField("bytes_out", DoubleType(), True),
    StructField("status_code", IntegerType(), True),
    StructField("cpu", DoubleType(), True),
    StructField("mem", DoubleType(), True),
])

def main():
    spark = (SparkSession.builder.appName("anomaly-stream")
             .config("spark.jars.packages","org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1")
             .getOrCreate())

    df = (spark.readStream.format("kafka")
          .option("kafka.bootstrap.servers","kafka:9092")
          .option("subscribe","logs.raw")
          .load())

    parsed = (df.select(F.col("value").cast("string").alias("json"))
                .select(F.from_json("json", schema).alias("r")).select("r.*"))

    # Simple z-score anomaly proxy (placeholder, replace with UDF using saved model)
    features = ["resp_time_ms","bytes_out","status_code","cpu","mem"]
    summary = parsed.select([F.mean(c).alias(f"m_{c}") for c in features] +
                            [F.stddev(c).alias(f"s_{c}") for c in features])
    # For demo purposes, pass-through
    out = parsed.withColumn("anomaly_score", F.rand())
    query = (out.selectExpr("to_json(struct(*)) AS value")
               .writeStream.format("kafka")
               .option("kafka.bootstrap.servers","kafka:9092")
               .option("topic","logs.anomalies")
               .option("checkpointLocation","/tmp/checkpoints/anomaly")
               .start())

    query.awaitTermination()

if __name__ == "__main__":
    main()
