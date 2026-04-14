import numpy as np
import time
import concurrent.futures
from typing import Any, Tuple, List, Type

from .interfaces import MetaEngineInterface, Algorithm
from .models import EngineConfig, ExecutionMetrics
from .analyzer import ProblemAnalyzer
from .selector import AlgorithmSelector

class OptimizerEngine(MetaEngineInterface):
    """
    Orchestrates execution of candidates asynchronously and scores outcomes.
    """
    
    def __init__(self, config: EngineConfig = EngineConfig()):
        self.config = config

    def _score_run(self, metrics: ExecutionMetrics) -> float:
        """Score based on: Score = W1(Acc) - W2(Time_ms) - W3(Mem) """
        time_penalty = metrics.execution_time_ms / self.config.max_time_ms
        mem_penalty = metrics.peak_memory_bytes / (1024 * 1024 * 1024) # Relative to 1GB
        score = (
            self.config.w_accuracy * metrics.accuracy_score - 
            self.config.w_time * time_penalty - 
            self.config.w_memory * mem_penalty
        )
        return score

    def _execute_single(self, alg_cls: Type[Algorithm], data: np.ndarray) -> Tuple[str, Any, ExecutionMetrics]:
        alg = alg_cls()
        start = time.perf_counter()
        # Mocking peak memory since we don't have C++ telemetry yet
        
        try:
            result = alg.execute(data, self.config.model_dump())
        except Exception as e:
            # Fallback path if an algorithm errors out
            result = None
            
        end = time.perf_counter()
        
        metrics = ExecutionMetrics(
            execution_time_ms=(end - start) * 1000.0,
            peak_memory_bytes=data.nbytes,  # Simplified wrapper
            accuracy_score=0.9 if result is not None else 0.0
        )
        return alg.name, result, metrics

    def optimize_and_run(self, data: np.ndarray) -> Any:
        profile = ProblemAnalyzer.analyze(data)
        candidates = AlgorithmSelector.get_candidates(profile)
        
        if not candidates:
            raise RuntimeError("No suitable algorithms found for this profile.")
            
        # Meta-Algorithm Engine Parallel Execution
        best_result = None
        best_score = float('-inf')
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(candidates)) as executor:
            futures = {
                executor.submit(self._execute_single, cls, data): cls 
                for cls in candidates
            }
            
            for future in concurrent.futures.as_completed(futures):
                name, output, metrics = future.result()
                score = self._score_run(metrics)
                
                # Debug logging in proto mode
                print(f"[HyperCore] {name} completed in {metrics.execution_time_ms:.2f}ms. Score: {score:.4f}")
                
                if score > best_score and output is not None:
                    best_score = score
                    best_result = output
                    
        return best_result
