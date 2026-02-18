# Prometheus Python Client Example

This is a simple Python application that demonstrates how to collect and expose metrics using the Prometheus client library.

## Prerequisites

- Python 3.6+
- pip

## Installation

1. Clone the repository (if you haven't already).
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python app.py
```

The application will start an HTTP server on port 8000 and expose metrics at `http://localhost:8000/metrics`.

## Metrics

The application exposes the following custom metrics:

- `app_requests_total`: Total number of requests (Counter)
- `app_requests_in_progress`: Number of requests currently being processed (Gauge)
- `app_request_latency_seconds`: Request latency distribution (Histogram)

It continuously simulates requests in a loop to generate data.
