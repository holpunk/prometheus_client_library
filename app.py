import time
import random
from prometheus_client import start_http_server, Counter, Gauge, Histogram

# Define metrics
REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests')
IN_PROGRESS = Gauge('app_requests_in_progress', 'Number of requests in progress')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency in seconds')

def process_request():
    """Simulate processing a request."""
    REQUEST_COUNT.inc()
    IN_PROGRESS.inc()
    
    # Simulate work
    latency = random.uniform(0.1, 0.5)
    time.sleep(latency)
    
    REQUEST_LATENCY.observe(latency)
    IN_PROGRESS.dec()

if __name__ == '__main__':
    # Start up the server to expose the metrics.
    print("Starting Prometheus metrics server on port 8000...")
    start_http_server(8000)
    
    # Simulate application running
    print("Application is running. Press Ctrl+C to stop.")
    while True:
        process_request()
        time.sleep(random.uniform(0.5, 2.0))
