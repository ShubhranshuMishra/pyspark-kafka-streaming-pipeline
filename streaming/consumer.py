from pyspark.sql import functions as F

from schema import clickstream_schema

KAFKA_BOOTSTRAP = "localhost:9092"
TOPIC = "clickstream-events"
CHECKPOINT_PATH = "./checkpoints/clickstream_metrics"
OUTPUT_PATH = "./output/clickstream_metrics"


raw_stream = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP)
    .option("subscribe", TOPIC)
    .option("startingOffsets", "latest")
    .load()
)

parsed_stream = (
    raw_stream.selectExpr("CAST(value AS STRING) AS payload")
    .select(F.from_json("payload", clickstream_schema).alias("data"))
    .select("data.*")
)

metrics = (
    parsed_stream.withWatermark("event_timestamp", "10 minutes")
    .groupBy(
        F.window("event_timestamp", "5 minutes"),
        F.col("product_id"),
        F.col("event_type"),
    )
    .agg(F.count("*").alias("event_count"))
)

query = (
    metrics.writeStream.outputMode("append")
    .format("delta")
    .option("checkpointLocation", CHECKPOINT_PATH)
    .start(OUTPUT_PATH)
)

query.awaitTermination()
