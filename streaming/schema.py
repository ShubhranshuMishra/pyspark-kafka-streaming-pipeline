from pyspark.sql.types import StringType, StructField, StructType, TimestampType


clickstream_schema = StructType(
    [
        StructField("event_id", StringType(), False),
        StructField("user_id", StringType(), False),
        StructField("session_id", StringType(), False),
        StructField("product_id", StringType(), True),
        StructField("event_type", StringType(), False),
        StructField("event_timestamp", TimestampType(), False),
    ]
)
