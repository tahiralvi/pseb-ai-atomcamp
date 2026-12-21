# print("Hello World!")

# variables
# type function
# change directory

# make a calculator

def calculator(num1, num2, operation):
  """
    Performs basic arithmetic operations on two numbers.
    Supported operations: '+', '-', '*', '/'
    """
  if operation == '+':
    return num1 + num2
  elif operation == '-':
    return num1 - num2
  elif operation == '*':
    return num1 * num2
  elif operation == '/':
    if num2 == 0:
      return 'Error: Cannot divide by zero'
    return num1 / num2
  else:
    return 'Error: Invalid operation'


print("Addition")  
print(calculator(20, 5, '+')) 
print("Subtraction")  
print(calculator(200, 5, '-'))  
print("Multiplication") 
print(calculator(100, 5, '*'))  
print("Division") 
print(calculator(500, 5, '/'))  




