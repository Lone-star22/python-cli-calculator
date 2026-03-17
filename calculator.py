import sys
from cal_function import plus, minus, times, divide
while True:
    menu = input("[1] CHOOSE AN OPERATION  [2] EXIT: ").strip()
    if menu == "1":
        while True:
            operation = input("+, -, *, / or 'q' to quit: ")
            if operation not in ["+", "-", "*", "/", "q"]:
                print("Invalid operation")
                continue
            if operation == "q":
                break
            try:
                x = float(input("Num 1: "))
                y = float(input("Num 2: "))
            except ValueError:
                print("Invalid number")
            else:
                result = None
                if operation == "+":
                    result = plus(x, y)
                elif operation == "-":
                    result = minus(x, y)
                elif operation == "*":
                    result = times(x, y)
                elif operation == "/":
                    result = divide(x, y)
                print(f"Result: {result}")
    elif menu == "2":
        sys.exit()

    else:
        print("Invalid input")