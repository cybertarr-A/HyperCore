import typer
import numpy as np
import time

from typing import Optional
from hypercore.core.engine import OptimizerEngine
from hypercore.core.models import EngineConfig
from hypercore.core.registry import AlgorithmRegistry

# Pre-load algorithms directly when Typer starts
from hypercore import algorithms

app = typer.Typer(help="HyperCore CLI - The Polyglot Performance Orchestrator")

@app.command()
def info():
    """List all registered algorithms in the engine."""
    typer.echo("HyperCore initialized.\nRegistered Algorithms:")
    registry = AlgorithmRegistry.list_algorithms()
    for name, kind in registry.items():
        typer.echo(f" - {name} [{kind}]")

@app.command()
def benchmark(
    size: int = typer.Option(100_000, help="Number of elements in the random array"),
    dense: bool = typer.Option(True, help="Use dense data vs sparse data")
):
    """Run an optimization benchmark with random data."""
    typer.echo(f"Generating {'dense' if dense else 'sparse'} dataset of size N={size}...")
    
    if dense:
        data = np.random.rand(size)
    else:
        # Simulate sparsity: 95% zeros
        data = np.zeros(size)
        indices = np.random.choice(size, int(size * 0.05), replace=False)
        data[indices] = np.random.rand(len(indices))
        
    engine = OptimizerEngine(config=EngineConfig())
    
    typer.echo("Starting Meta-Optimization engine...")
    start_time = time.perf_counter()
    _ = engine.optimize_and_run(data)
    end_time = time.perf_counter()
    
    typer.echo(f"Optimization complete in {(end_time - start_time) * 1000.0:.2f}ms.")

if __name__ == "__main__":
    app()
