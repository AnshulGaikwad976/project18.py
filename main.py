 #Function with 1 iteration (O(1))
def multiply_one_iteration(n, m):
    return n * m


# Function with N iterations (O(N))
def multiply_n_iterations(n, m):
    result = 0
    for i in range(n):
        result += m
    return result


# Input from user
n = int(input("Enter value of N: "))
m = int(input("Enter value of M: "))

# Output
print("Using 1 iteration (O(1)):", multiply_one_iteration(n, m))
print("Using N iterations (O(N)):", multiply_n_iterations(n, m))