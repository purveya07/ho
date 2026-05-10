import random
import time
from concurrent.futures import ThreadPoolExecutor

def sequential_bubble_sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

def compare_and_swap(arr, i):

    if arr[i] > arr[i + 1]:
        arr[i], arr[i + 1] = arr[i + 1], arr[i]


def parallel_bubble_sort(arr):

    n = len(arr)

    for phase in range(n):

        with ThreadPoolExecutor() as executor:

            if phase % 2 == 0:

                executor.map(
                    lambda i: compare_and_swap(arr, i),
                    range(0, n - 1, 2)
                )

            else:

                executor.map(
                    lambda i: compare_and_swap(arr, i),
                    range(1, n - 1, 2)
                )

    return arr


if __name__ == "__main__":

    size = int(input("Enter size of array: "))

    original = [random.randint(1, 1000) for _ in range(size)]

    print("\nOriginal Array:")
    print(original)

    seq_arr = original.copy()

    start = time.perf_counter()

    sequential_bubble_sort(seq_arr)

    end = time.perf_counter()

    sequential_time = end - start

    print("\nSequential Bubble Sort Result:")
    print(seq_arr)

    print(f"Sequential Time: {sequential_time:.6f} seconds")

    par_arr = original.copy()

    start = time.perf_counter()

    parallel_bubble_sort(par_arr)

    end = time.perf_counter()

    parallel_time = end - start

    print("\nParallel Bubble Sort Result:")
    print(par_arr)

    print(f"Parallel Time: {parallel_time:.6f} seconds")

    speedup = sequential_time / parallel_time

    print(f"\nSpeedup: {speedup:.2f}x")