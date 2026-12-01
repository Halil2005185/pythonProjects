runTimeNumber = int(input("How many numbers do you want to enter? "))

numbers = []
total = 0

for i in range(runTimeNumber):
    number = int(input(f"Enter number {i + 1}: "))
    total += number
    numbers.append(number)

maximum = numbers[0]
minimum = numbers[0]

for number in numbers:
    if number > maximum:
        maximum = number

    if number < minimum:
        minimum = number

print("The numbers entered are:", numbers)  
print("The sum is:", total)
print("The average is:", total / runTimeNumber)
print("The maximum is:", maximum)
print("The minimum is:", minimum)