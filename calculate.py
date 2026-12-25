while True:
    op = input("Enter operation/exit : ")

    if op.lower() == 'exit':
        print("EXIT")
        break

    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))

    if op == '+':
        print(num1 + num2)
    elif op == '-':
        print(num1 - num2)
    elif op == '*':
        print(num1 * num2)
    elif op == '/':
        if num2 != 0:
            print(num1 / num2)
        else:
            print("Cannot divide by 0 ")
    else:
        print("Invalid operation")

    choice = input("Continue? (yes/no): ")

    if choice.lower() == 'no':
        print("calculator stopped")
        break