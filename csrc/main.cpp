#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <omp.h>
#include <iostream>

namespace py = pybind11;

// A simple natively multithreaded test function to demonstrate Python-C++ zero copy
void multiply_array_parallel(py::array_t<double> data, double multiplier) {
    auto buf = data.request();
    
    if (buf.ndim != 1) {
        throw std::runtime_error("Number of dimensions must be one");
    }

    double *ptr = static_cast<double *>(buf.ptr);
    size_t size = buf.size;

    // Utilize OpenMP to parallelize the simple mathematical reduction
    #pragma omp parallel for
    for (size_t i = 0; i < size; i++) {
        ptr[i] *= multiplier;
    }
}

// Meta engine mock native hook
int get_max_threads() {
    #ifdef _OPENMP
        return omp_get_max_threads();
    #else
        return 1;
    #endif
}

PYBIND11_MODULE(_hypercore_native, m) {
    m.doc() = "HyperCore Native C++ Accelerators via pybind11";
    
    m.def("multiply_array_parallel", &multiply_array_parallel, 
        "Multiply array in-place heavily utilizing OpenMP",
        py::arg("data"), py::arg("multiplier"));
        
    m.def("get_max_threads", &get_max_threads, 
        "Check how many threads the native engine can utilize");
}
