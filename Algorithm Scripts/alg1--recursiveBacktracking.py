import time
import random

def Algorithm1(A):
    """
    Main driver: initializes array B and calls Compute on the first element.
    """
    N = len(A)
    # Make B of length N+1 so we can index from 1..N if we wish
    B = [0] * (N + 1)
    Compute(A, B, 1)
    # No explicit return is needed, as the result is printed in Dump.

def Compute(A, B, i):
    """
    Recursively explores all ways of 'including' or 'excluding' A[i].
    """
    N = len(A)
    # If we've passed the end of the array, dump the current contents of B
    if i > N:
        Dump(B)
        return
    
    # Exclude A[i] by setting B[i] = 0
    B[i] = 0
    Compute(A, B, i + 1)
    
    # Include A[i] by placing A[i-1] into B[i] 
    B[i] = A[i - 1]
    Compute(A, B, i + 1)
    
    # Reset B[i] back to zero (clean-up step, though not strictly necessary here)
    B[i] = 0

def Dump(B):

    for j in range(1, len(B)):
        if B[j] != 0:
            print(B[j], end=' ')
    print()  # move to next line after printing one subset
    
#-----------------------
if __name__ == "__main__":
    # List of input sizes you want to test
    N_sizes = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    
    elapsed_times = []

    for n in N_sizes:
        

        A = [random.randint(1, 1000) for _ in range(n)]
        #A = [random.randrange(1, 1001, 2) for _ in range(n)]
        #A = [random.randrange(2, 1001, 2) for _ in range(n)]
        #A = [random.randrange(0, 1000, 10) for _ in range(n)]
        #A = [random.randrange(0, 1000, 100) for _ in range(n)]
        #A = sorted([random.randint(1, 1000) for _ in range(n)], reverse=True)
        #A = sorted([random.randint(1, 1000) for _ in range(n)])
        
        print("Generated array A:")
        print(A)

        # Start timing
        start_time = time.perf_counter()
        
        # Run the algorithm
        Algorithm1(A)
        
        # End timing
        end_time = time.perf_counter()
        
        # Calculate and store elapsed time
        elapsed = end_time - start_time
        elapsed_times.append(elapsed)
        print(f"Elapsed time: {elapsed:.6f} seconds\n")

    # Print summary of results
    print("Summary of Execution Times")
    for n, t in zip(N_sizes, elapsed_times):
        print(f"N={n} => Time={t:.6f} seconds")


