import random
import time

def Algorithm5(A, N):
    # Create a temporary array B (1-indexed, so size N+1)
    B = [0] * (N + 1)
    
    j = 1
    
    # Continue merging until the subarray size is almost the full array
    while j <= N - 1:
        # Start at the beginning of the array for each pass
        i = 1
        while i <= N - j:
            # tp is the starting index of the current merge segmen
            p = i
            # m is the last index of the left subarray in this merge
            m = i + j - 1
            # r is the ending index of the right subarray, not going past N
            r = min(i - 1 + 2*j, N)

            # Copy the left subarray from A to B in reverse order
            for u in range(m + 1, p - 1, -1):
                B[u - 1] = A[u - 1]

            # Copy the right subarray from A to B in reverse order
            for x in range(m, r):
                B[r + m - x] = A[x + 1]

            # Set up pointers for merging back into A
            u = p  # pointer for left half in B
            v = r  # pointer for right half in B

            # Merge the the left and right arrays from B back into A in sorted order
            for w in range(p, r + 1):
                if B[v] < B[u]:
                    A[w] = B[v]
                    v -= 1
                else:
                    A[w] = B[u]
                    u += 1

            # Move to the next pair of subarrays to merge
            i += 2 * j

        # Double the subarray size for the next pass
        j *= 2


#-----------------------------------------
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

        # Time the execution of Algorithm5
        start_time = time.perf_counter()
        Algorithm5(A, n)
        end_time = time.perf_counter()

        elapsed_time = end_time - start_time
        elapsed_times.append(elapsed_time)

        # Print or store the time for this N
        print(f"For N={n}, time={elapsed_time:.6f} seconds")

    # After the loop, you have all the times stored in elapsed_times.
    # You can print a summary or process them further:
    print("\nSummary of times:")
    for n, t in zip(N_sizes, elapsed_times):
        print(f"N={n} -> Time={t:.6f} seconds")

