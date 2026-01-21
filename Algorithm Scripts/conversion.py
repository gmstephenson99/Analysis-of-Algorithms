
N = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

Lst = []

def alg1(N):
    cpu_speed = (2.1 * (10 ** 9))
    for value in N:
        output = ((value * (2 ** value)) / cpu_speed)
        Lst.append(output)
    return

def conversion(array):
    new_list = []
    for value in array:
       converted = (value * 3.9992) / 0.0008
       converted_str = f"{converted:.6f}s" 
       new_list.append(converted_str)
    print(new_list)

def clear_list(list):
    del list[:]
    print(list)

alg1(N)
conversion(Lst)