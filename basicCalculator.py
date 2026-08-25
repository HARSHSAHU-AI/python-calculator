a = int(input("ENTER FIRST NUMBER:"))
b = int(input("ENTER SECOND NUMBER: "))

operation = input("ENTER OPERATION(*, -, +, /)")
print(operation)
if operation == "+":
    print(a+b)
elif operation == "-":
    print(a-b)
elif operation == "*":
    print(a*b)
elif operation == "/":
    print(a/b)