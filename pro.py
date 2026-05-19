def multiply_once(a, b):
    return a * b
def multiply_n_times(a, b):
    result = 0
    for i in range(b):
        result = result + a
    return result
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Using 1 iteration:", multiply_once(num1, num2))
print("Using N iterations:", multiply_n_times(num1, num2))