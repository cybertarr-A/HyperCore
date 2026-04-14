import pytest
import numpy as np

def test_native_pybind11_extension():
    try:
        import hypercore._hypercore_native as native
    except ImportError:
        pytest.fail("Native engine did not load.")
        
    threads = native.get_max_threads()
    assert threads >= 1
    
    data = np.array([1.0, 2.0, 3.0])
    # In-place multiplier check
    native.multiply_array_parallel(data, 2.0)
    
    assert data[0] == 2.0
    assert data[1] == 4.0
    assert data[2] == 6.0
