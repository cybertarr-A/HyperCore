cmake_minimum_required(VERSION 3.15...3.27)
project(${SKBUILD_PROJECT_NAME} LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Find pybind11 (provided by scikit-build-core build-env)
find_package(pybind11 CONFIG REQUIRED)

# Check for OpenMP support
find_package(OpenMP)

# Define the native library
pybind11_add_module(_hypercore_native MODULE csrc/main.cpp)

if(OpenMP_CXX_FOUND)
    target_link_libraries(_hypercore_native PRIVATE OpenMP::OpenMP_CXX)
endif()

# Install the native module into the 'hypercore' python package
install(TARGETS _hypercore_native DESTINATION hypercore)
