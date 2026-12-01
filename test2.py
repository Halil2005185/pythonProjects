class Animal:
    alive = True;

class Dog(Animal):
    def speak(slef):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Car(Cat):
    super().speak();

animals = [Dog() , Cat() , Car()]

for animal in animals:
    animal.speak()