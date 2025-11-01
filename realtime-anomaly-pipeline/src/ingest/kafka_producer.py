import json, random, time
from datetime import datetime
from kafka import KafkaProducer

def generate_event():
    return {
        "ts": datetime.utcnow().isoformat(),
        "resp_time_ms": abs(random.gauss(120, 30)),
        "bytes_out": abs(int(random.gauss(5_000, 1_000))),
        "status_code": random.choice([200,200,200,200,500,502,404]),
        "cpu": abs(random.gauss(40, 10)),
        "mem": abs(random.gauss(60, 15)),
    }

def main(bootstrap="kafka:9092", topic="logs.raw", rate=50):
    prod = KafkaProducer(bootstrap_servers=bootstrap, value_serializer=lambda v: json.dumps(v).encode())
    while True:
        prod.send(topic, generate_event())
        prod.flush()
        time.sleep(max(0.0, 1.0/rate))

if __name__ == "__main__":
    main()
