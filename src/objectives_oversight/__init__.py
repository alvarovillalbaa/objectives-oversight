"""AI-04 research recommendations; no execution or authorization authority."""

from .evaluation import evaluate, pareto
from .routing import route
from .audit import audit, estimate

__version__ = "0.1.0"
__all__ = ["evaluate", "route", "audit", "estimate", "pareto"]
