firstNumber = input("Enter the first number: ")
secondNumber = input("Enter the second number: ")
semicolon = input("Enter a equation symbol + ,  * , / , - ")

def calculate(firstNumber, secondNumber, semicolon):
    if semicolon == "+":
        return float(firstNumber) + float(secondNumber)
    elif semicolon == "-":
        return float(firstNumber) - float(secondNumber)
    elif semicolon == "*":
        return float(firstNumber) * float(secondNumber)
    elif semicolon == "/":
        if float(secondNumber) != 0:
            return float(firstNumber) / float(secondNumber)
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operator"
result = calculate(firstNumber, secondNumber, semicolon)
print("The result is: ", result)