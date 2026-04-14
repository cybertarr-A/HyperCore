from pydantic import BaseModel, Field
from typing import Dict, Any

class ExecutionMetrics(BaseModel):
    """
    Tracks telemetry outputs from algorithm runs (mostly reported from C++).
    """
    execution_time_ms: float = Field(..., description="Time taken to execute in milliseconds")
    peak_memory_bytes: int = Field(..., description="Peak memory consumed during execution")
    accuracy_score: float = Field(default=1.0, description="Estimated solution accuracy (1.0 = perfect/optimal)")
    
class EngineConfig(BaseModel):
    """
    HyperCore engine constraints and weights.
    """
    w_accuracy: float = 1.0     # W1
    w_time: float = 1.0         # W2
    w_memory: float = 0.5       # W3
    max_time_ms: float = 5000.0 # Upper bound
    short_circuit: bool = True  # Stop slower algorithms if heur. is good enough
