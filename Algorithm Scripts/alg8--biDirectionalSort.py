import random
import time

#Swapping values
def CompSwap(x, y):

    if x > y:
        return y, x
    return x, y

#traverses the array forwards and backwards, swapping elements that are out of place
#until i is not longer less than j, resulting in an ordered array
def Algorithm8(A, N):

    i = 1
    j = N
    while i < j:
        # Forward pass: from index i to j-1, compare and swap adjacent elements.
        for k in range(i, j):
            CompSwap(A[k], A[k+1])
        # Backward pass: from index j-1 down to i+1, compare and swap adjacent elements.
        for k in range(j-1, i, -1):
            CompSwap(A[k-1], A[k])
        i += 1
        j -= 1
    return A

# ---------------------------
# Driver code
if __name__ == "__main__":
    # List of sizes to test.
    test_sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100]

    # This list will store tuples (N, elapsed_time)
    results = []

    for n in test_sizes:
        print(f"\nTesting N = {n}")

        # Generate a 1-based list A (A[0] is a dummy element).
        # Uncomment one of the following lines to choose how A is generated:
        #A = [0] + [random.randint(1, 1000) for _ in range(n)]
        #A = [0] + [random.randrange(1, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(2, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 10) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 100) for _ in range(n)]
        #A = [0] + sorted([random.randint(1, 1000) for _ in range(n)], reverse=True)
        A = [0] + sorted([random.randint(1, 1000) for _ in range(n)])

        print("Array A (first 20 elements):", A[1:21])

        start_time = time.perf_counter()
        Algorithm8(A, n)
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time

        results.append((n, elapsed_time))
        print("Sorted A (first 20 elements):", A[1:21])
        print(f"Time taken: {elapsed_time:.6f} seconds")

    print("\nSummary of Times:")
    for n, t in results:
        print(f"N = {n} -> Time = {t:.6f} seconds")

