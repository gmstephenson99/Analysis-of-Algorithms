import random
import time

def random_between(p, r):
    return random.randint(p, r)

#defining Swap
def swap(A, x, y):
    A[x], A[y] = A[y], A[x]

def Algorithm4(A):
    """
    Finds the median (the (N+1)//2-th smallest element) of A[1..N].
    A[0] is unused.
    """
    N = len(A) - 1
    i = (N + 1) // 2  # median position if N is odd
    val = Compute(A, 1, N, i)
    return val

#to search the list by searching either right or left side each split to find the median.  
def Compute(A, p, r, i):
    if p == r:
        return A[p]

    n = random_between(p, r)
    pivot_value = A[n]
    swap(A, n, r)  # Move pivot to end

    j = p
    for z in range(p, r):
        if A[z] <= pivot_value:
            swap(A, z, j)
            j += 1

    swap(A, j, r)  # pivot moves to final position
    k = j

    if k == i:
        return A[k]
    elif k < i:
        return Compute(A, k + 1, r, i)
    else:
        return Compute(A, p, k - 1, i)

def Dump(val):
    print(val)

# ---------------------------
# Driver code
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

        # Time the execution of Algorithm4
        start_time = time.perf_counter()
        median_val = Algorithm4(A)
        end_time = time.perf_counter()

        elapsed_time = end_time - start_time
        elapsed_times.append(elapsed_time)

        # Print or store the median and time for this N
        print(f"For N={n}, median={median_val}, time={elapsed_time:.6f} seconds")

    # After the loop, you have all the times stored in elapsed_times.
    # You can print a summary or process them further:
    print("\nSummary of times:")
    for n, t in zip(N_sizes, elapsed_times):
        print(f"N={n} -> Time={t:.6f} seconds")


