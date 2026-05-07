import random
import time

def generate_data(n=1_000_000):
    return [random.randint(0, 65535) for _ in range(n)]

def builtin_sort(arr):
    return sorted(arr)

def counting_sort(arr):
    max_val = 65535
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    output = []
    for i in range(len(count)):
        output.extend([i] * count[i])
    return output

def radix_sort(arr):
    def counting_sort_radix(arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10
        for i in range(n):
            idx = (arr[i] // exp) % 10
            count[idx] += 1
        for i in range(1, 10):
            count[i] += count[i-1]
        i = n - 1
        while i >= 0:
            idx = (arr[i] // exp) % 10
            output[count[idx] - 1] = arr[i]
            count[idx] -= 1
            i -= 1
        for i in range(n):
            arr[i] = output[i]
    
    max_val = max(arr) if arr else 0
    exp = 1
    while max_val // exp > 0:
        counting_sort_radix(arr, exp)
        exp *= 10
    return arr

def run_experiment():
    data = generate_data()
    print(f"資料生成完成: {len(data):,} 個 16-bit 整數")
   
    start = time.perf_counter()
    sorted_builtin = builtin_sort(data[:])
    t1 = time.perf_counter() - start
    print(f"Python sorted() : {t1:.4f} 秒")
   
    start = time.perf_counter()
    sorted_count = counting_sort(data[:])
    t2 = time.perf_counter() - start
    print(f"Counting Sort : {t2:.4f} 秒")
   
    start = time.perf_counter()
    data_copy = data[:]
    sorted_radix = radix_sort(data_copy)
    t3 = time.perf_counter() - start
    print(f"Radix Sort : {t3:.4f} 秒")
   
    assert sorted_builtin == sorted_count == sorted_radix, "排序結果不一致！"
    print("三種排序結果一致 ✓")

if __name__ == "__main__":
    run_experiment()