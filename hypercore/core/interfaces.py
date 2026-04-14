from abc import ABC, abstractmethod
from typing import Any, Dict, List
import numpy as np

class Algorithm(ABC):
    """
    Abstract base class for all algorithmic approaches in HyperCore.
    """
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Name of the algorithm."""
        pass
        
    @property
    @abstractmethod
    def algorithm_type(self) -> str:
        """Type of the algorithm (e.g., 'heuristic', 'parallel', 'optimization')."""
        pass

    @abstractmethod
    def execute(self, data: np.ndarray, config: Dict[str, Any]) -> Any:
        """
        Execute the algorithm and return raw results.
        Must be implemented by subclasses.
        """
        pass
        
    def estimate_time_complexity(self, n: int) -> float:
        """Estimate the big-O complexity scaling relative to the number of elements."""
        return n * np.log(n)  # Default fallback metric

class MetaEngineInterface(ABC):
    """
    Interface for the overarching execution engine.
    """
    
    @abstractmethod
    def optimize_and_run(self, data: np.ndarray) -> Any:
        pass
