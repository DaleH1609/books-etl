import os
import sys
import time
import subprocess
from dotenv import load_dotenv

load_dotenv()

def run_pipeline():
    print("=" * 50)
    print("Starting Books ETL Pipeline")
    print("=" * 50)

    consumer_process = subprocess.Popen(
        [sys.executable, "consumer.py"],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )

    time.sleep(5)

    producer_process = subprocess.Popen(
        [sys.executable, "producer.py"],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )

    producer_process.wait()
    print("\nProducer finished scraping!")

    print("Waiting for consumer to finish processing...")
    time.sleep(10)

    consumer_process.terminate()
    print("\nPipeline complete! ✅")
    print("=" * 50)

if __name__ == "__main__":
    run_pipeline()