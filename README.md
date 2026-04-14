# HyperCore 🚀

**HyperCore** is a cross-platform, multi-language performance engine. It dynamically orchestrates High-Level algorithms in Python and natively offloads aggressive computational workloads to C++ zero-copy OpenMP threading layers.

This guide provides instructions for compiling the native extensions and running the system efficiently across both Windows and Linux environments.

---

## 🛠 Prerequisites

HyperCore integrates Python and C++ seamlessly via `pybind11` and `scikit-build-core`. Therefore, a C++17 compatible compiler is required on your system to dynamically compile the native modules the first time you install the library.

### Linux (Ubuntu/Debian)
Open your terminal and install the GNU compiler toolchain alongside Python development headers:
```bash
sudo apt update
sudo apt install build-essential python3-dev python3-venv cmake
```
*(Note: `build-essential` includes GCC/G++ which intrinsically supports OpenMP out of the box).*

### Windows
You must install the **Microsoft Visual C++ (MSVC) Build Tools**.
1. Download the [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/).
2. Run the installer and select the "**Desktop development with C++**" workload.
3. Keep default options (ensure MSVC v143+ and Windows 10/11 SDK are checked).
4. Restart your terminal / PC if necessary.

---

## 📦 Installation & Build Process

Because we employ `scikit-build-core`, installing the package via `pip` natively invokes `CMake` behind the scenes to compile the C++ `pybind11` codebase. 

### 1. Create a Virtual Environment
It is highly recommended to build HyperCore inside an isolated virtual environment to prevent system package collisions.

**Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install HyperCore
Once activated, run the following command from the root of the repository. This will resolve dependencies, trigger the CMake native build, and install the package dynamically.

```bash
# Install with 'dev' dependencies (pytest, black, etc.)
pip install -e .[dev]
```
*Depending on hardware, the initial CMake native compilation might take a few moments.*

---

## 🚦 Usage

Once installation is verified, HyperCore installs a global CLI command hook `hypercore` via the Typer library.

### Checking System Registry
Verify that the `OptimizerEngine` sees both the Python Fallback algorithms and the natively compiled C++ OpenMP plugins.

```bash
hypercore info
```
Expected Output:
```text
HyperCore initialized.
Registered Algorithms:
 - FastHeuristicSort [heuristic]
 - ParallelThreadSort [parallel]
 - DeepOptimizationSort [optimization]
 - NativeOpenMPMultiplier [parallel]
```

### Running Benchmarks
You can manually run the `OptimizerEngine` testing sequence:
```bash
# General dense execution benchmarking
hypercore benchmark --size 500000 --dense

# Test high-sparsity routing fallback
hypercore benchmark --size 100000 --no-dense
```

---

## 🧪 Testing

To ensure the native thread-pool mutability and Python data array abstractions communicate without segfaults or memory leaks, run the `pytest` suite:

```bash
pytest tests/
```

Check out `csrc/main.cpp` to understand how OpenCV/Data is translated to `py::array_t` structures with OpenMP pragmas!
