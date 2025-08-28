# Parent class
class Animal:
    def move(self):
        pass  # to be overridden by each animal

# Child classes with their own move()
class Dog(Animal):
    def move(self):
        return "🐕 Running on the ground!"

class Bird(Animal):
    def move(self):
        return "🐦 Flying in the sky!"

class Fish(Animal):
    def move(self):
        return "🐟 Swimming in the water!"

class Snake(Animal):
    def move(self):
        return "🐍 Slithering on the ground!"

# Polymorphism in action
animals = [Dog(), Bird(), Fish(), Snake()]

for a in animals:
    print(a.move())
