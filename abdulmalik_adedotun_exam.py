# Question 1 - Calculator
def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mult(a, b):
    return a * b
def div(a, b):
    if b!= 0:
        return a / b
    else:
        return "Error, number mustn't be zero"

def calculator():
    print("***** BASIC CALCULATOR ******")

while True:
    print("##### CALCULATOR ######")
    print("1. Addition\n")
    print("2. Subtraction\n")
    print("3. Multiplication\n")
    print("4. Divisio\n")
    print("5. Exit")

    choice = input("choose an operation from 1-5: ").strip()
    if choice == "5":
        print("Thanks for using Calculator")
        break
    try:
        if choice in ["1", "2", "3", "4"]:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter a second number: "))
            if choice == "1":
                # num1 = int(input("Enter the first number"))
                # num2 = int(input("Enter a second number"))
                ans = add(num1, num2)
                print("Choose operation (+, -, *, /) or 'exit' to quit: /")
                print(f"Result: {ans}")
            elif choice == "2":
                ans = sub(num1, num2)
                print("Choose operation (+, -, *, /) or 'exit' to quit: /")
                print(f"Result: {ans}")
            elif choice == "3":
                ans = mult(num1, num2)
                print("Choose operation (+, -, *, /) or 'exit' to quit: /")
                print(f"Result: {ans}")
            elif choice == "4":
                ans = div(num1, num2)
                print("Choose operation (+, -, *, /) or 'exit' to quit: /")
                print(f"Result: {ans}")
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid number, enter a valid number")

if __name__ == "main":
    calculator()



#Question 2 - Completing code
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break
    else:
        num = int(user_input)   # convert to integer
    
        if num % 2 == 0:
            print("The number is even")
        else:
            print("The number is odd")



# Question 3 - Identifying Error and correcting
while True:
    age = input("Enter your age (or type exit to quit): ")
    if age == "exit":
        print("Goodbye!")
        break

    try:
        num = int(age)
        if num >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except:
        print("Invalid input")