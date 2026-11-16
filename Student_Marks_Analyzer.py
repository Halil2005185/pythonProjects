print("add 5 name of students and the marks")

students = {}
total_marks = 0
for i in range(5):
    name = input(f"Enter the name of student {i + 1}: ")
    marks = float(input(f"Enter the marks of {name}: "))
    if marks < 0 or marks > 100:
        print("Invalid marks. Please enter a value between 0 and 100.")
        marks = float(input(f"Enter the marks of {name}: "))
    
    students[name] = marks
    total_marks += marks

def calculate_average(total_marks):
    return total_marks / 5

print("The students and their marks are:")
for name, marks in students.items():
    print(f"{name}: {marks}")

average_marks = calculate_average(total_marks)
print("The total marks are:", total_marks)
print("The average marks are:", average_marks)