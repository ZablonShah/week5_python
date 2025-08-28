# Parent class
class Superhero:
    def __init__(self, name, power, health):
        self.name = name
        self.power = power
        self.__health = health  # Encapsulated (private)

    # Encapsulation: Getter and Setter
    def get_health(self):
        return f"{self.name} has {self.__health} HP"

    def take_damage(self, amount):
        self.__health = max(0, self.__health - amount)
        return f"{self.name} took {amount} damage! {self.get_health()}"

    def attack(self):
        return f"{self.name} attacks with {self.power}!"

# Child class
class FlyingHero(Superhero):
    def __init__(self, name, power, health, flight_speed):
        super().__init__(name, power, health)  # inherit parent attributes
        self.flight_speed = flight_speed

    # Polymorphism: Overriding attack method
    def attack(self):
        return f"{self.name} swoops down at {self.flight_speed} km/h and strikes with {self.power}!"

    def fly(self):
        return f"{self.name} is flying at {self.flight_speed} km/h!"

# Create objects
hero1 = Superhero("Iron Fist", "Chi Punch", 100)
hero2 = FlyingHero("Falcon", "Wing Strike", 120, 300)

# Use the objects
print(hero1.attack())
print(hero1.take_damage(30))
print(hero1.get_health())

print(hero2.attack())   # polymorphism in action
print(hero2.fly())
print(hero2.take_damage(50))
