def calculator():
    while True:
        try:
            a = float(input("Enter the first number: "))
            b = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.\n")
            continue

        print("What kind of operation would you like to perform?\n"
              "Press + for addition\n"
              "Press - for subtraction\n"
              "Press * for multiplication\n"
              "Press / for division")

        operation = input("Enter the operation you want to perform: ")

        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "*":
            result = a * b
        elif operation == "/":
            if b == 0:
                print("Error: Division by zero is not allowed.\n")
                continue
            result = a / b
        else:
            print("Invalid operation. Please try again.\n")
            continue

        print("The result is:", result)

        again = input("\nDo you want to perform another calculation? (y/n): ").lower()
        if again != "y":
            print("Thanks for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    calculator()
