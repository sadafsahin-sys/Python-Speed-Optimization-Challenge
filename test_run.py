import time
from optimization_script import process_data_cython

start = time.time()
# ১ মিলিয়ন রেকর্ডের জন্য পরীক্ষা করুন
process_data_cython(1000000)
end = time.time()

print(f"Cython মডিউলের সময় লেগেছে: {end - start:.4f} সেকেন্ড")
