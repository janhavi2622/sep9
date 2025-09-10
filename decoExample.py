#Create your own decorator for functions 
def calculation_update(func):
    def inner(a, b, c):
        result = func(a, b, c)  
        return result
    return inner

@calculation_update
def multiply_three_numbers(x, y, z):
    return x * y * z

multiply_result = multiply_three_numbers(10, 20, 30)
print("Product is:", multiply_result)
