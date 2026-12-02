class Library:
    def __init__(self , name):
        self.name = name
        self.books = []

    def add_book(self , book):
        self.books.append(book)

    def list_books(self):
        return [f"Title: {book.title}, Author: {book.author}" for book in self.books]

class Book:
    def __init__(self , title, author):
        self.title = title
        self.author = author


library = Library("New York Public Library")
book1 = Book("To Kill a Mockingbird", "Harper Lee") 
book2 = Book("1984", "George Orwell")
book3 = Book("Pride and Prejudice", "Jane Austen")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(f"Books in {library.name}:")
print(library.list_books())


class Engine:
    def __init__(self, horse_power):
        self.horsepower = horse_power

class Wheel:
    def __init__(self, size):
        self.size = size

class Car:
    def __init__(self , make, model, horse_power, wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(horse_power)
        self.wheels = [Wheel(wheel_size) for wheel in range(4)]

    def display_car(self):
        return f"Car: {self.make} {self.model}, Horsepower: {self.engine.horsepower}, Wheels: {self.wheels[0].size} inches"

car = Car("Toyota", "Camry", 200, 18)

print(car.display_car())