# cython: language_level=3
import numpy as np
cimport numpy as cnp

def process_data_cython(int size):
    cdef cnp.ndarray[double, ndim=2] data = np.random.rand(size, 3)
    # আপনার লজিক এখানে একইভাবে কাজ করবে
    data[data < 0.05] = np.nan
    # ... বাকি লজিক যোগ করুন
    return np.mean(data, axis=1)
