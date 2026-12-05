# def calculate(a, b):
#     return a + b

# result = calculate(10,3)
# print(result)

# def multiply(a, b):
#     return a * b 

# result = multiply(10,3)
# print(result)

# result = multiply(3,5)
# print(result)

# result = multiply(2,5)
# print(result)

# def calculate(a, b):
#     return a + b

# x = calculate(5,10)
# y = calculate(2,3)

# print(x * y)

# def func(name , age):
#     return(f"Меня зовут {name} мне {age} лет.")

# result = func("Амир",17)
# print(result)


# def calculate_age(birth_year,current_year):
#     return current_year - birth_year

# result = calculate_age(2010,2026)
# print(result)
    
    
def check_number(number):
    if number > 0:
        return("Больше 0")
    
    elif number < 0:
        return("Меньше 0")
    
    elif number == 0:
        return("0")
    
result = check_number(0)
print(result)