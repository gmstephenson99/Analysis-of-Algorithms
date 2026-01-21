import random
import time

#counting sort algorithm
#Counts the frequency of a number in A and places those counts in B
#then we update values in A based off those counts in B into an ordered array. 
def Algorithm7(A, N):

    # Create an auxiliary array B with indices 0..N (we use indices 1...N)
    B = [0] * (N + 1)
    
    # Count the frequency of each value in A[1..N]
    for i in range(1, N + 1):
        B[A[i]] += 1

    i = 1
    # Reconstruct A from the counts in B:
    for j in range(1, N + 1):
        # For each occurrence of value j, place j into A
        for k in range(B[j]):
            A[i] = j
            i += 1

    return A

# ---------------------------
# Driver Code
if __name__ == "__main__":
    # List of test sizes (N values)
    test_sizes = [500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500]

    # This list will store tuples of (N, elapsed_time)
    results = []

    for n in test_sizes:
        print(f"\nTesting N = {n}")

        # Generate the array A (1-based, so A[0] is a dummy element)
        # Uncomment one of the following lines to choose how A is generated:

        #A = [0] + [random.randint(1, n) for _ in range(n)]
        #A = [0] + [random.randrange(1, n+1, 2) for _ in range(n)]
        #A = [0] + [random.randrange(2, n+1, 2) for _ in range(n)]
        #A = [0] + [random.randrange(0, n, 10) for _ in range(n)]
        #A = [0] + [random.randrange(0, n, 100) for _ in range(n)]
        #A = [0] + sorted([random.randint(1, n) for _ in range(n)], reverse=True)
        A = [0] + sorted([random.randint(1, n) for _ in range(n)])

        
        print("Array A:", A[:])

        # Time the execution of Algorithm7
        start_time = time.perf_counter()
        Algorithm7(A, n)
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time

        results.append((n, elapsed_time))
        print(f"Time taken: {elapsed_time:.6f} seconds")

    # Print a summary of results
    print("\nSummary of Times:")
    for n, t in results:
        print(f"N = {n} -> Time = {t:.6f} seconds")
