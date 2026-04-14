import time
import numpy as np
from typing import Dict, Any

from hypercore.core.interfaces import Algorithm
from hypercore.core.registry import AlgorithmRegistry

# Try to load the C++ module 
try:
    import hypercore._hypercore_native as native
    NATIVE_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Native backend not available ({e})")
    NATIVE_AVAILABLE = False

@AlgorithmRegistry.register("NativeOpenMPMultiplier")
class NativeOpenMPAlgorithm(Algorithm):
    @property
    def name(self) -> str:
        return "NativeOpenMPMultiplier"

    @property
    def algorithm_type(self) -> str:
        return "parallel"

    def execute(self, data: np.ndarray, config: Dict[str, Any]) -> Any:
        if not NATIVE_AVAILABLE:
            raise RuntimeError("Native PyBind11 backend failed to compile/load.")
            
        # Creating a copy to simulate multiplying an array, since our native bridges are in-place
        working_data = np.copy(data)
        
        # This executes purely in C++ releasing the Python GIL
        native.multiply_array_parallel(working_data, 2.5) 
        
        return working_data
