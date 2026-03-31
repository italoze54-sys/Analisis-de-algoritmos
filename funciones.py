def sum_two_numbers(number_1, number_2):
   return number_1 + number_2
result = sum_two_numbers(5, 10)
print(f"La suma de 5 y 10 es: {result}")

def spam():
    global eggs  # Declare that we're modifying the global variable
    eggs = 'spam'  # This changes the global variable

eggs = 'global'
spam()  # Function modifies global variable
print(eggs)  # Prints 'spam', not 'global'