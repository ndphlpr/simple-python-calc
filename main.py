first_num = float(input("Enter your first number"))
second_num = float(input("Enter your second number"))
func = str(input("Enter your function (add, subtract, multiply, or divide) "))
add = (first_num + second_num)
subtract = (first_num - second_num)
mult = (first_num * second_num)
div = (first_num / second_num)
if func == "*":
    print (f"Your answer is {mult:.2f}")
elif func == "+":
    print (f"Your answer is {add:.2f}")
elif func == "-":
    print (f"Your answer is {subtract:.2f}")
elif second_num == "0":
    print ("Division by zero is not possible.")
elif func == "/":
    print (f"Your answer is {div:.2f}")
else:
    print ("The function you entered was invalid, restart the program and try using it again.")
