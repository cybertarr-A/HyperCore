from typing import Dict, Type
from .interfaces import Algorithm

class AlgorithmRegistry:
    """
    A dynamic plugin registry to manage available computational algorithms.
    """
    _registry: Dict[str, Type[Algorithm]] = {}

    @classmethod
    def register(cls, name: str):
        """Decorator to register a new algorithm into the registry."""
        def wrapper(algorithm_class: Type[Algorithm]):
            cls._registry[name] = algorithm_class
            return algorithm_class
        return wrapper

    @classmethod
    def get(cls, name: str) -> Type[Algorithm]:
        if name not in cls._registry:
            raise KeyError(f"Algorithm '{name}' is not registered.")
        return cls._registry[name]

    @classmethod
    def list_algorithms(cls) -> Dict[str, str]:
        """Returns a dict of algorithm names and their specified types."""
        return {
            name: cls._registry[name]().algorithm_type 
            for name in cls._registry.keys()
        }
