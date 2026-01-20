# CryptoStream: Real-time Data Lakehouse

This project implements a real-time data pipeline for cryptocurrency trade data.

## Architecture
- **Source:** Binance WebSocket API
- **Ingestion:** Python Producer -> Redpanda (Kafka)
- **Storage:** MinIO (S3 Compatible)
- **Processing:** Apache Spark (Structured Streaming)
- **Query:** Trino (Iceberg Catalog)

## Prerequisites
- Docker & Docker Compose
- Python 3.9+

## Getting Started

### 1. Start Infrastructure
Run the complete stack using Docker Compose:
```bash
docker-compose up -d
```
This starts:
- Redpanda (Kafka): `localhost:9092` (Console: `localhost:8081`)
- MinIO (S3): `localhost:9000` (Console: `localhost:9001`, User: `admin`, Pass: `password`)
- Spark Master: `localhost:8080`
- Trino: `localhost:8083`

### 2. Run Producer
Install dependencies and run the producer to stream data from Binance to Redpanda:
```bash
cd producer
pip install -r requirements.txt
python main.py
```

### 3. Verify
Access Redpanda Console at `http://localhost:8081` to see the `crypto.trades.raw` topic being populated.
