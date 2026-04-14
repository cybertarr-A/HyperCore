import pytest
import numpy as np
import hypercore.algorithms
from hypercore.core.engine import OptimizerEngine
from hypercore.core.models import EngineConfig

def test_engine_run_dense_small():
    engine = OptimizerEngine(config=EngineConfig(max_time_ms=5000.0))
    data = np.random.rand(100)
    
    # Should run and return an array smoothly
    result = engine.optimize_and_run(data)
    assert result is not None
    assert len(result) == 100

def test_engine_profile_selection():
    from hypercore.core.analyzer import ProblemAnalyzer
    from hypercore.core.selector import AlgorithmSelector
    
    # Tiny dataset
    profile1 = ProblemAnalyzer.analyze(np.zeros(10))
    candidates1 = AlgorithmSelector.get_candidates(profile1)
    
    # Should not include parallel for N=10
    has_parallel = any(c().algorithm_type == 'parallel' for c in candidates1)
    assert not has_parallel
    
    # Massive dataset
    profile2 = ProblemAnalyzer.analyze(np.zeros(2_000_000))
    candidates2 = AlgorithmSelector.get_candidates(profile2)
    
    # Should not include optimization for huge N
    has_opt = any(c().algorithm_type == 'optimization' for c in candidates2)
    assert not has_opt
