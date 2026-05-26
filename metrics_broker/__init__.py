"""Prometheus metrics exporter that collects custom application metrics and exposes them in OpenMetrics format"""

from .core import MetricsBroker

__all__ = ["MetricsBroker"]
__version__ = "1.0.0"
