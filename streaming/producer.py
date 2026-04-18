import json
from pathlib import Path

from kafka import KafkaProducer


KAFKA_BOOTSTRAP = "localhost:9092"
TOPIC = "clickstream-events"
SAMPLE_EVENTS_PATH = Path("../sample-data/clickstream-events.jsonl")


producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP,
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)

with SAMPLE_EVENTS_PATH.open("r", encoding="utf-8") as handle:
    for line in handle:
        producer.send(TOPIC, json.loads(line))

producer.flush()
