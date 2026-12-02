class Student:
    count = 0
    total_gpa = 0
    def __init__(self, name , gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa
    def get_info(self):
        return f"{self.name}: {self.gpa}"

    @classmethod
    def get_count(cls):
        return f"Total students: {cls.count}"

    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        return cls.total_gpa / cls.count

student1 = Student("Halil", 3.5)
student2 = Student("Ahmet", 4.0)
student3 = Student("Mehmet", 3.8)
student4 = Student("Ayşe", 3.9)
student5 = Student("Fatma", 3.7)

print(Student.get_count())
print(Student.get_average_gpa())