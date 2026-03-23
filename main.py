name = input("Enter your name: ")
print(f'Hi {name} and welcome to the calculator!')


def calculator(num1, num2):
            if operator == '+':
                return num1 + num2
            elif operator == '-':
                return num1 - num2
            elif operator == '*':
                return num1 * num2
            elif operator == '/':
                return num1 / num2
            elif operator == '^':
                return num1 ** num2
            else:
                return 0

while True:
    NUM1 = int(input("Enter your first number: "))
    NUM2 = int(input("Enter your second number: "))
    operator = input("Enter your operator ('+','-','*','/','^': ")

    if operator == '/' and NUM2 == 0:
        print("you cannot divide by zero!")
        continue

    print(f"{NUM1} {operator} {NUM2} =" , calculator(NUM1, NUM2))

    should_continue = input("Would you like to perform another calculation? (y/n): ")
    if should_continue == 'n':
        print("Thank you for your time!")
        break