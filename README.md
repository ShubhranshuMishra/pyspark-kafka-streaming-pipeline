# PySpark Kafka Streaming Pipeline

Near real-time data engineering project that consumes clickstream events from Kafka, applies Structured Streaming transformations, and writes rolling product engagement metrics to Delta.

## Business Scenario
An e-commerce team wants live product engagement visibility for merchandising and growth teams. Clickstream data is published to Kafka and processed in PySpark for five-minute rolling metrics.

## Tech Stack
- Apache Kafka
- PySpark Structured Streaming
- Delta Lake
- Docker Compose

## Architecture
```mermaid
flowchart LR
    A["JSON clickstream events"] --> B["Kafka topic"]
    B --> C["PySpark Structured Streaming"]
    C --> D["Windowed aggregations"]
    D --> E["Delta output tables"]
    E --> F["Real-time dashboard / BI"]
```

## Repository Layout
```text
docker-compose.yml
streaming/consumer.py
streaming/producer.py
streaming/schema.py
sample-data/clickstream-events.jsonl
```

## Example Output
| window_start | product_id | event_type | event_count |
| --- | --- | --- | ---: |
| 2026-04-19 10:00:00 | SKU-101 | view | 14 |
| 2026-04-19 10:00:00 | SKU-101 | add_to_cart | 4 |
| 2026-04-19 10:05:00 | SKU-205 | purchase | 2 |

## Why This Project Helps
- Shows experience with streaming pipelines, not just batch ETL
- Includes watermarking and window aggregations
- Gives interviewers a concrete event-driven architecture to discuss
- Fits well with IoT, telemetry, and real-time analytics roles

## How To Run
1. Start Kafka and Zookeeper with Docker Compose.
2. Use `producer.py` to publish sample events from the provided JSONL file.
3. Run `consumer.py` to generate rolling Delta metrics.
4. Inspect output files or query them from Spark SQL.
