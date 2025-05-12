import random
import time

# Quicksort Functions
def partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1

def quicksort(a, low=0, high=None):
    if high is None:
        high = len(a) - 1
    if low < high:
        pivot_index = partition(a, low, high)
        quicksort(a, low, pivot_index - 1)
        quicksort(a, pivot_index + 1, high)

# Generate 10 million random integers
arr = [random.randint(0, 10000000) for _ in range(10_000_000)]

# Measure time taken by custom quicksort
start_time = time.time()
quicksort(arr)
end_time = time.time()

print("Sorting completed.")
print(f"Time taken: {end_time - start_time:.2f} seconds")
