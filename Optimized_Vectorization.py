import numpy as np
import time

def process_data_optimized(size):
    # বিশাল ডেটাসেট তৈরি (Dummy data)
    data = np.random.rand(size, 3)
    
    # Missing value হ্যান্ডলিং (প্রতিস্থাপন)
    # যেখানে মান ০.০৫ এর কম, সেখানে NaN বসালাম
    data[data < 0.05] = np.nan
    
    # Missing value পূরণ করা (Mean দিয়ে)
    col_mean = np.nanmean(data, axis=0)
    inds = np.isnan(data)
    data[inds] = np.take(col_mean, np.where(inds)[1])
    
    # Vectorized computation (লুপ ছাড়াই ক্যালকুলেশন)
    # প্রতিটি রো-এর গড় বের করা
    result = np.mean(data, axis=1)
    return result

# পারফরম্যান্স টেস্ট
if __name__ == "__main__":
    size = 1000000 # 1M records
    start_time = time.time()
    
    output = process_data_optimized(size)
    
    end_time = time.time()
    print(f"Processed {size} records in {end_time - start_time:.4f} seconds.")
