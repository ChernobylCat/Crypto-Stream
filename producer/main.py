import asyncio
import websockets
import json
from kafka import KafkaProducer
import os

# Configuration
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
TOPIC_NAME = 'crypto.trades.raw'
BINANCE_WS_URL = "wss://stream.binance.com:9443/ws/btcusdt@trade"

# Initialize Producer
producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

async def binance_listener():
    async with websockets.connect(BINANCE_WS_URL) as websocket:
        print(f"Connected to {BINANCE_WS_URL}")
        while True:
            try:
                message = await websocket.recv()
                data = json.loads(message)
                
                # TODO: Parse and validate data
                # {'e': 'trade', 'E': 123456789, 's': 'BTCUSDT', 'p': '0.001', ...}
                
                # Send to Kafka
                future = producer.send(TOPIC_NAME, value=data)
                # future.get(timeout=10) # Blocking, useful for debugging not prod
                
                print(f"Sent: {data['p']}")
                
            except Exception as e:
                print(f"Error: {e}")
                break

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(binance_listener())
