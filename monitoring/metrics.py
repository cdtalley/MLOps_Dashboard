"""Metrics collection for model monitoring."""

import logging
import time
from typing import Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime
from collections import defaultdict

try:
    from prometheus_client import Counter, Histogram, Gauge
    PROMETHEUS_AVAILABLE = True
except ImportError:
    PROMETHEUS_AVAILABLE = False
    logger = logging.getLogger(__name__)
    logger.warning("Prometheus client not available")

logger = logging.getLogger(__name__)


@dataclass
class ModelMetrics:
    """Metrics for model performance."""
    prediction_count: int = 0
    error_count: int = 0
    avg_latency: float = 0.0
    avg_confidence: float = 0.0
    data_drift_score: float = 0.0
    last_updated: datetime = field(default_factory=datetime.now)


class MetricsCollector:
    """Collects and tracks model metrics."""
    
    def __init__(self, use_prometheus: bool = True):
        self.use_prometheus = use_prometheus and PROMETHEUS_AVAILABLE
        self.metrics: Dict[str, ModelMetrics] = defaultdict(ModelMetrics)
        
        # Initialize Prometheus metrics if available
        if self.use_prometheus:
            self.prediction_counter = Counter(
                'model_predictions_total',
                'Total number of predictions',
                ['model_name']
            )
            self.error_counter = Counter(
                'model_errors_total',
                'Total number of errors',
                ['model_name', 'error_type']
            )
            self.latency_histogram = Histogram(
                'model_latency_seconds',
                'Prediction latency',
                ['model_name']
            )
            self.confidence_gauge = Gauge(
                'model_confidence_avg',
                'Average prediction confidence',
                ['model_name']
            )
        
        logger.info("Initialized metrics collector")
    
    def record_prediction(
        self,
        model_name: str,
        latency: float,
        confidence: Optional[float] = None,
        success: bool = True
    ):
        """Record a prediction."""
        metrics = self.metrics[model_name]
        metrics.prediction_count += 1
        metrics.last_updated = datetime.now()
        
        # Update average latency
        total = metrics.prediction_count
        metrics.avg_latency = (
            (metrics.avg_latency * (total - 1) + latency) / total
        )
        
        if confidence is not None:
            metrics.avg_confidence = (
                (metrics.avg_confidence * (total - 1) + confidence) / total
            )
        
        if not success:
            metrics.error_count += 1
        
        # Update Prometheus metrics
        if self.use_prometheus:
            self.prediction_counter.labels(model_name=model_name).inc()
            self.latency_histogram.labels(model_name=model_name).observe(latency)
            if confidence is not None:
                self.confidence_gauge.labels(model_name=model_name).set(
                    metrics.avg_confidence
                )
    
    def record_error(
        self,
        model_name: str,
        error_type: str,
        error_message: Optional[str] = None
    ):
        """Record an error."""
        metrics = self.metrics[model_name]
        metrics.error_count += 1
        metrics.last_updated = datetime.now()
        
        if self.use_prometheus:
            self.error_counter.labels(
                model_name=model_name,
                error_type=error_type
            ).inc()
        
        logger.error(f"Error in {model_name} ({error_type}): {error_message}")
    
    def record_data_drift(
        self,
        model_name: str,
        drift_score: float
    ):
        """
        Record data drift score.
        
        Drift detection strategy:
        - Score represents distribution shift (0=no drift, 1=complete drift)
        - Threshold of 0.7 indicates significant change requiring attention
        - In production: Use statistical tests (KS test, PSI) on feature distributions
        - Can trigger automated retraining or alert data science team
        """
        metrics = self.metrics[model_name]
        metrics.data_drift_score = drift_score
        metrics.last_updated = datetime.now()
        
        if drift_score > 0.7:  # Threshold for drift alert
            logger.warning(
                f"High data drift detected for {model_name}: {drift_score}"
            )
    
    def get_metrics(self, model_name: str) -> ModelMetrics:
        """Get metrics for a model."""
        return self.metrics.get(model_name, ModelMetrics())
    
    def get_all_metrics(self) -> Dict[str, ModelMetrics]:
        """Get all metrics."""
        return dict(self.metrics)
    
    def reset_metrics(self, model_name: Optional[str] = None):
        """Reset metrics for a model or all models."""
        if model_name:
            if model_name in self.metrics:
                del self.metrics[model_name]
        else:
            self.metrics.clear()
        
        logger.info(f"Reset metrics for {model_name or 'all models'}")


def timing_decorator(metrics_collector: MetricsCollector, model_name: str):
    """Decorator for timing function execution."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = time.time()
            success = True
            confidence = None
            
            try:
                result = func(*args, **kwargs)
                
                # Try to extract confidence from result
                if isinstance(result, dict):
                    confidence = result.get("confidence")
                
                return result
            except Exception as e:
                success = False
                metrics_collector.record_error(model_name, type(e).__name__, str(e))
                raise
            finally:
                latency = time.time() - start_time
                metrics_collector.record_prediction(
                    model_name,
                    latency,
                    confidence,
                    success
                )
        
        return wrapper
    return decorator

