print("========================")
print("      Calculator")
print("========================")

def add(first_number, second_number):
        return first_number + second_number

def subtract(first_number,second_number):
    return first_number - second_number

def multiply(first_number,second_number):
    return first_number * second_number

def divide(first_number,second_number):
    return first_number / second_number

def pow_number(first_number,second_number):
    return first_number ** second_number

def modulo(first_number,second_number):
    return first_number % second_number

history = []

while True:

    print("1. New Calculation")
    print("2. Show History")
    print("3. Clear History")
    print("4. Save History to File")
    print("5. Exit")

    menu = input("Choose: ")

    if menu == "1":
        try:
            first_number = float(input("enter your number ="))
            operator = input("Enter operator (+, -, *, /) :")
            second_number = float(input("enter your second number ="))
        except ValueError:
            print("please enter a valid number!")
            continue

        result = None

        if operator == "+":
            result = add(first_number, second_number)
        elif operator == "-":
            result = subtract(first_number , second_number)
        elif operator == "*":
            result = multiply(first_number , second_number)
        elif operator == "/":
            if second_number == 0:
                print("you cannot divide by zero!")
            else:
                result = divide(first_number , second_number)
        elif operator == "**":
            result = pow_number(first_number , second_number)
        elif operator == "%":
            result = modulo(first_number , second_number)
        else:
            print("Invalid operator!")

        if result is not None:
                history.append(f"{first_number} {operator} {second_number} = {result}")
                print(result)

    elif menu == "2":
        if len(history) == 0:
            print("History is empty!")
        else:
            for item in history:
                print(item)

    elif menu == "3":
        history.clear()
        print("History cleared successfully!")

    elif menu == "4":
        with open("history.txt", "a") as file:
            for item in history:
                file.write(item + "\n")

    elif menu == "5":
        break

file = open("hello.txt","a")
file.write("Hello Nima+\n+Welcome to Python")
file.close()
