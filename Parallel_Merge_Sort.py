import random
import time
from multiprocessing import Pool, cpu_count


# ---------------- MERGE FUNCTION ----------------

def merge(left, right):

    result = []

    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ---------------- SEQUENTIAL MERGE SORT ----------------

def sequential_merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = sequential_merge_sort(arr[:mid])
    right = sequential_merge_sort(arr[mid:])

    return merge(left, right)


# ---------------- PARALLEL MERGE SORT ----------------

def parallel_merge_sort(arr):

    if len(arr) <= 1:
        return arr

    # Threshold to avoid excessive process creation
    if len(arr) < 1000:
        return sequential_merge_sort(arr)

    mid = len(arr) // 2

    left_half = arr[:mid]
    right_half = arr[mid:]

    with Pool(processes=2) as pool:

        left_sorted, right_sorted = pool.map(
            sequential_merge_sort,
            [left_half, right_half]
        )

    return merge(left_sorted, right_sorted)


# ---------------- DRIVER CODE ----------------

if __name__ == "__main__":

    size = int(input("Enter size of array: "))

    # Generate random array
    original = [random.randint(1, 100000) for _ in range(size)]

    print("\nOriginal Array (first 20 elements):")
    print(original[:20])

    # Sequential Merge Sort
    seq_arr = original.copy()

    start = time.perf_counter()

    seq_sorted = sequential_merge_sort(seq_arr)

    end = time.perf_counter()

    sequential_time = end - start

    print("\nSequential Merge Sort Completed")

    print("First 20 Sorted Elements:")
    print(seq_sorted[:20])

    print(f"Sequential Time: {sequential_time:.6f} seconds")

    # Parallel Merge Sort
    par_arr = original.copy()

    start = time.perf_counter()

    par_sorted = parallel_merge_sort(par_arr)

    end = time.perf_counter()

    parallel_time = end - start

    print("\nParallel Merge Sort Completed")

    print("First 20 Sorted Elements:")
    print(par_sorted[:20])

    print(f"Parallel Time: {parallel_time:.6f} seconds")

    # Speedup
    speedup = sequential_time / parallel_time

    print(f"\nSpeedup: {speedup:.2f}x")

    # CPU Information
    print(f"CPU Cores Used: {cpu_count()}")