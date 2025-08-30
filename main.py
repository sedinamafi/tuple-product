def calculate_product_loop(numbers_tuple):
    product = 1  
    for number in numbers_tuple:
        product *= number  
    return product

my_tuple = (2, 3, 4, 5)
result = calculate_product_loop(my_tuple)
print(f"The product of {my_tuple} is: {result}")