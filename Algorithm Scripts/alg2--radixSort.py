import math
import time
import random

def Algorithm2(A):
    """
    makes a copy of A (the original list), then computes the 2N‐element
    result using two passes (mod and division) and finally dumps B.
    """
    original = A[:]    # make a copy of the original list, so A remains unchanged
    B = Compute(original)
    Dump(B)

def Compute(A):
    """
    1. Compute size = floor(sqrt(N)) + 1.
    2. First pass: For each element x in A, append x to bucket Z[x mod size].
       Then collect the buckets in order into B (first N slots).
    3. Second pass: Reinitialize buckets Z.
       For each element x in A, append x to bucket Z[int(x / size)].
       (We convert x/size to int so that it becomes an integer index.)
       Then collect the buckets in order into B (the next N slots).
    Returns:
         B, a list of length 2*N.
    """
    N = len(A)
    size = int(math.floor(math.sqrt(N))) + 1

    # Allocate B to hold 2*N elements.
    B = [None] * (2 * N)
    
    ## First pass: distribute by x mod size.
    # Create 'size' buckets (each bucket is a list).
    Z = [[] for _ in range(size)]
    
    for x in A:
        bucket_index = x % size
        Z[bucket_index].append(x)
    
    # Collect pass #1: iterate over each bucket and copy its elements into B.
    counter = 0
    for i in range(size):
        for x in Z[i]:
            B[counter] = x
            counter += 1

    ## Second pass: distribute by x / size.
    # Reinitialize the buckets.
    Z = [[] for _ in range(size)]
    for x in A:
        # Use x / size (as a float) then convert to int (i.e., floor)
        bucket_index = int(x / size)
        # Optionally clamp bucket_index to ensure it is in [0, size-1]
        if bucket_index >= size:
            bucket_index = size - 1
        Z[bucket_index].append(x)
    
    # Collect pass #2: iterate over each bucket and copy its elements into B.
    for i in range(size):
        for x in Z[i]:
            B[counter] = x
            counter += 1

    return B

def Dump(B):

    for x in B:
        print(x, end=' ')
    print()

# ------------------------------
if __name__ == "__main__":

    # List of input sizes you want to test
    N_sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100]

    # This list will store the elapsed times for each N
    elapsed_times = []

    # Loop over each desired N
    for n in N_sizes:
        # Generate A in the style you want, by commenting/uncommenting:

        #A = [0] + [random.randint(1, 1000) for _ in range(n)]
        #A = [0] + [random.randrange(1, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(2, 1001, 2) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 10) for _ in range(n)]
        #A = [0] + [random.randrange(0, 1000, 100) for _ in range(n)]
        #A = [0] + sorted([random.randint(1, 1000) for _ in range(n)], reverse=True)
        A = [0] + sorted([random.randint(1, 1000) for _ in range(n)])

        print("Generated array A:")
        print(A)
        
        # Time the execution of Algorithm2.
        start_time = time.perf_counter()
        Algorithm2(A)
        end_time = time.perf_counter()
        
        elapsed = end_time - start_time
        elapsed_times.append(elapsed)

        print(f"Elapsed time: {elapsed:.6f} seconds")

    print("\nSummary of times:")
    for n, t in zip(N_sizes, elapsed_times):
        print(f"N={n} -> Time={t:.6f} seconds")






