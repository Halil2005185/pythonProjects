firstNumber =  int(input("Enter the first number: "))
secondNumber = int(input("Enter the second number: "))
thirdNumber = int(input("Enter the third number: "))
fourthNumber = int(input("Enter the fourth number: "))
fifthNumber = int(input("Enter the fifth number: "))

def average(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber):
    sum = firstNumber + secondNumber + thirdNumber + fourthNumber + fifthNumber
    return sum

def calculate_average(sum):
    average = sum / 5
    return average

def find_max(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber):
    return max(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber)

def find_min(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber):
    return min(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber)

sum = average(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber)
avg = calculate_average(sum)
max_num = find_max(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber)
min_num = find_min(firstNumber, secondNumber, thirdNumber, fourthNumber, fifthNumber)

print("The sum is: ", sum)
print("The average is: ", avg)
print("The maximum is: ", max_num)
print("The minimum is: ", min_num)