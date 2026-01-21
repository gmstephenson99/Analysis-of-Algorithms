import random
import time

def swap(A, x, y):
    """Swaps the elements in A at indices x and y."""
    A[x], A[y] = A[y], A[x]

#searches all permutations of A until the sorted set is found. 
#if not, then we try swapping, then search again until found
def Algorithm6(A, i, N):
    if i == N:
        # Check if the array is sorted (from index 1 to N)
        for j in range(1, N):
            if A[j] > A[j+1]:
                return False
        return True

    # First, try not swapping at position i.
    if Algorithm6(A, i + 1, N):
        return True

    # Otherwise, try swapping A[i] with each element after it.
    for j in range(i + 1, N + 1):
        swap(A, i, j)
        if Algorithm6(A, i + 1, N):
            return True
        swap(A, i, j)  # backtrack

    return False

# ---------------------------
# Example usage / driver code
if __name__ == "__main__":
    # Define the list of sizes you want to test.
    # NOTE: Algorithm6 is factorial-time, so use very small sizes for practical runs.
    N = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    # The following is the list as provided in the pseudocode description,
    # e.g. test_sizes = [100, 200, 300, ..., 1100]
    # However, such large values will not complete in any reasonable time.
    # test_sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100]

    # This list will store tuples (N, elapsed_time)
    results = []

    for n in N:
        print(f"\nTesting N = {n}")

        # Uncomment one of the following lines to choose how A is generated:
        #A = [0] + [random.randint(1, 1000) for _ in range(n)]
        #A = [0] + [random.randrange(1, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(2, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 10) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 100) for _ in range(n)]
        #A = [0] + sorted([random.randint(1, 1000) for _ in range(n)], reverse=True)
        A = [0] + sorted([random.randint(1, 1000) for _ in range(n)])
        
        print("Array A (1-based):", A[1:])

        start_time = time.perf_counter()
        result = Algorithm6(A, 1, n)
        end_time = time.perf_counter()
        elapsed = end_time - start_time

        results.append((n, elapsed))
        print(f"Result: {result} (True means a sorted permutation was found)")
        print(f"Time taken: {elapsed:.6f} seconds")

    print("\nSummary of times:")
    for n, t in results:
        print(f"N = {n} -> Time = {t:.6f} seconds")
