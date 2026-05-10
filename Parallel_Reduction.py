import random
import time
from multiprocessing import Pool, cpu_count

def chunk_sum(chunk):
    return sum(chunk)


def chunk_min(chunk):
    return min(chunk)


def chunk_max(chunk):
    return max(chunk)

def parallel_sum(arr, processes):

    chunk_size = len(arr) // processes

    chunks = [
        arr[i:i + chunk_size]
        for i in range(0, len(arr), chunk_size)
    ]

    with Pool(processes=processes) as pool:
        partial_sums = pool.map(chunk_sum, chunks)

    return sum(partial_sums)


def parallel_min(arr, processes):

    chunk_size = len(arr) // processes

    chunks = [
        arr[i:i + chunk_size]
        for i in range(0, len(arr), chunk_size)
    ]

    with Pool(processes=processes) as pool:
        partial_mins = pool.map(chunk_min, chunks)

    return min(partial_mins)


def parallel_max(arr, processes):

    chunk_size = len(arr) // processes

    chunks = [
        arr[i:i + chunk_size]
        for i in range(0, len(arr), chunk_size)
    ]

    with Pool(processes=processes) as pool:
        partial_maxs = pool.map(chunk_max, chunks)

    return max(partial_maxs)

if __name__ == "__main__":

    size = int(input("Enter size of array: "))

    arr = [random.randint(1, 100000) for _ in range(size)]

    print("\nFirst 20 Elements:")
    print(arr[:20])

    processes = cpu_count()

    print(f"\nUsing {processes} CPU cores")

    start = time.perf_counter()

    seq_sum = sum(arr)
    seq_min = min(arr)
    seq_max = max(arr)
    seq_avg = seq_sum / len(arr)

    end = time.perf_counter()

    sequential_time = end - start

    start = time.perf_counter()

    par_sum = parallel_sum(arr, processes)
    par_min = parallel_min(arr, processes)
    par_max = parallel_max(arr, processes)
    par_avg = par_sum / len(arr)

    end = time.perf_counter()

    parallel_time = end - start

    print("\n----- Sequential Results -----")
    print(f"Sum     : {seq_sum}")
    print(f"Min     : {seq_min}")
    print(f"Max     : {seq_max}")
    print(f"Average : {seq_avg:.2f}")

    print(f"Sequential Time: {sequential_time:.6f} seconds")

    print("\n----- Parallel Results -----")
    print(f"Sum     : {par_sum}")
    print(f"Min     : {par_min}")
    print(f"Max     : {par_max}")
    print(f"Average : {par_avg:.2f}")

    print(f"Parallel Time: {parallel_time:.6f} seconds")

    speedup = sequential_time / parallel_time

    print(f"\nSpeedup: {speedup:.2f}x")