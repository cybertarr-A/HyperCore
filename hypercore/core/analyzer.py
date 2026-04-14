import numpy as np
from pydantic import BaseModel, Field

class ProblemProfile(BaseModel):
    size: int = Field(..., description="Number of elements")
    dimensions: int = Field(..., description="Dimensionality of the array")
    sparsity: float = Field(..., description="Percentage of zero values (0 to 1)")
    variance: float = Field(..., description="Statistical variance of data points")

class ProblemAnalyzer:
    """
    Scans incoming data to extract structural metadata. 
    Limits scanning arrays systematically to prevent O(N) evaluation time on large N.
    """
    
    @staticmethod
    def analyze(data: np.ndarray) -> ProblemProfile:
        size = data.size
        dimensions = len(data.shape)
        
        # Sub-sample large arrays for memory/speed
        sub_sample = data.flatten()
        if size > 100_000:
            np.random.seed(42)  # Deterministic profiling 
            sub_sample = np.random.choice(sub_sample, size=10_000, replace=False)
            
        nonzero_count = np.count_nonzero(sub_sample)
        sparsity = 1.0 - (nonzero_count / len(sub_sample))
        variance = float(np.var(sub_sample))
        
        return ProblemProfile(
            size=size,
            dimensions=dimensions,
            sparsity=sparsity,
            variance=variance
        )
