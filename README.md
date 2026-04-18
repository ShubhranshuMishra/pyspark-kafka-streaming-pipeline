# PySpark Kafka Streaming Pipeline

Portfolio project that demonstrates a near real-time event processing pattern using Kafka and PySpark Structured Streaming.

## Stack
- Apache Kafka
- PySpark Structured Streaming
- Delta Lake
- Docker Compose

## Scenario
This project simulates clickstream events from an e-commerce platform and computes near real-time session and product metrics for downstream analytics.

## Repository Layout
```text
docker-compose.yml
streaming/consumer.py
streaming/schema.py
```

## What Recruiters Will Notice
- Event-driven data engineering
- Streaming aggregations
- Watermarking and late data handling
- Delta output for downstream analytics

## How To Run
1. Start Kafka locally with Docker Compose.
2. Produce sample JSON events into the `clickstream-events` topic.
3. Run the PySpark consumer.
4. Query the output Delta table for rolling metrics.
