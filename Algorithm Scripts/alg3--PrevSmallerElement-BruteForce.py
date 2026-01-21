import random
import time

def Algorithm3(A):

    N = len(A) - 1  # Because A[0] is unused
    B = [0] * (N + 1)
    C = [0] * (N + 1)

    # Step 1: Compute
    Compute(A, B, C, N)

    # Step 2: Find max in B
    m = 1
    for i in range(1, N + 1):
        if B[i] > m:
            m = B[i]

    # Step 3: Dump
    Dump(A, C, m)

    # Then return
    return

def Compute(A, B, C, N):
    #scans for an element for 2 --> N+1, until we find A[j] to satisfy A[j]<A[i] each iteration.  
    for i in range(2, N + 1):
        m = 0
        # Scan backwards from i-1 down to 1
        for j in range(i - 1, 0, -1):
            if A[j] < A[i]:
                m = j
                break
        B[i] = m + 1
        C[i] = i
    return

def Dump(A, C, i):
    
    #Recursively prints elements of A by following C[i].
    if i < 1:
        return

    Dump(A, C, C[i] - 1)
    print(A[i])
    return

# ---------------------------
# Example usage / driver code
if __name__ == "__main__":
    # Set the desired size for the array.
    N = int(input("Enter the size of the array: "))
    
    # Create a 1-based list A of length N+1.
    # A[0] is unused, A[1..N] are generated randomly (between 1 and 1000).
    #A = [0] + [random.randint(1, 1000) for _ in range(N)]
    #A = [0] + [random.randrange(1, 1001, 2) for _ in range(N)]
    #A = [0] + [random.randrange(2, 1001, 2) for _ in range(N)]
    #A = [0] + [random.randrange(0, 1000, 10) for _ in range(N)]
    #A = [0] + [random.randrange(0, 1000, 100) for _ in range(N)]
    #A = [0] + sorted([random.randint(1, 1000) for _ in range(N)], reverse=True)
    A = [0] + sorted([random.randint(1, 1000) for _ in range(N)])

    print("Generated array A (1-based):", A[1:])

    # Measure the execution time of Algorithm3.
    print("\nRunning Algorithm3...")
    start_time = time.perf_counter()
    Algorithm3(A)
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time

    print(f"\nElapsed time: {elapsed_time:.6f} seconds")


