# Crypto-Stream

> **Crypto Streamer** - High-throughput cryptocurrency market data ingestion and processing service.

---

This project implements a real-time data pipeline for cryptocurrency trade data, demonstrating a modern data engineering stack with Kafka-compatible streaming and data lake storage.

## 🏗 Architecture

```mermaid
graph LR
    Binance[Binance API]    --> Producer[Python Producer]
    Producer                --> Redpanda[Redpanda (Kafka)]
    Redpanda                --> Spark[Spark Streaming]
    Spark                   --> MinIO[MinIO (Iceberg Table)]
    MinIO                   --> Trino[Trino Query Engine]
```

## 🛠 Tech Stack

- **Ingestion**  : Python 3.10+ (Producer)
- **Streaming**  : Redpanda (Kafka compatible)
- **Storage**    : MinIO (S3 compatible)
- **Processing** : Apache Spark (Structured Streaming)
- **Query**      : Trino (Distributed SQL)

## 🚀 Getting Started

### 1. Start Infrastructure
Run the complete stack using Docker Compose:

```bash
docker-compose up -d
```

**Services:**
- **Redpanda**  : `localhost:9092` (Console: `localhost:8081`)
- **MinIO**     : `localhost:9000` (Console: `localhost:9001`)
- **Spark**     : `localhost:8080`
- **Trino**     : `localhost:8083`

### 2. Run Producer
Install dependencies and run the producer to stream data:

```bash
cd producer
pip install -r requirements.txt
python main.py
```

### 3. Verify Data
Access the Redpanda Console at `http://localhost:8081` to observe the `crypto.trades.raw` topic.

## 📄 License
MIT
