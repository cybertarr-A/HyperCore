from typing import List, Type
from .interfaces import Algorithm
from .analyzer import ProblemProfile
from .registry import AlgorithmRegistry

class AlgorithmSelector:
    """
    Selects viable candidate algorithms based on ProblemProfile characteristics.
    """
    
    @staticmethod
    def get_candidates(profile: ProblemProfile) -> List[Type[Algorithm]]:
        candidates = []
        all_algs = AlgorithmRegistry._registry.values()
        
        # Basic heuristic rule-base (to be replaced with AI later)
        for alg_cls in all_algs:
            alg_inst = alg_cls()
            alg_type = alg_inst.algorithm_type
            
            if alg_type == "parallel" and profile.size < 10_000:
                continue # Thread overhead too high for small N
                
            if alg_type == "heuristic" and profile.sparsity > 0.9:
                continue # Heuristics might fail edge cases in extreme sparsity
                
            if alg_type == "optimization" and profile.size > 1_000_000:
                continue # Genetic/SimAnneal is too slow for massive data
                
            candidates.append(alg_cls)
            
        return candidates
