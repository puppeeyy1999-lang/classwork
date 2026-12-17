import math

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
#     def resize(self,width):
#         self.width = width
#
# r = Rectangle(5,8)
# print(r.area())
# r.resize(8)
# print(r.area())


# class Counter:
#     def __init__(self):
#         self.value = 0
#     def increase(self):
#         step = 2
#         self.value += step
# c = Counter()
# for i in range(3):
#     c.increase()
# print(c.value)


# class Book:
#     def __init__(self,pages):
#         self.pages = pages
#
# a = Book(200)
# b = a
# c = Book(200)
# b.pages += 50
# c.pages += 100
# print(a.pages, b.pages, c.pages)
# print(a is b, a is c)


# class Player:
#     def __init__(self, name,score):
#         self.name = name
#         self.score = score
#
# def add_bonus(player):
#     player.score += 10
#
# players = [Player('Alex',20), Player('Mia',30)]
# add_bonus(players[0])
# for p in players:
#     print(p.name,p.score)



# class Pet:
#     def __init__(self, name, energy):
#         self.name = name
#         self._energy = max(0, min(energy, 100))
#     def rest(self):
#         self._energy = min(self._energy+20, 100)
#     def get_energy(self):
#         return self._energy
#
# pet = Pet('Milo', 95)
# pet.rest()
# print(pet.get_energy())

# class Pet:
#     def __init__(self, energy):
#         self.energy = energy
#     @property
#     def energy(self):
#         return self._energy
#     @energy.setter
#     def energy(self,value):
#         self._energy = max(0,min(100,value))
#     def rest(self):
#         self.energy += 20
# pet = Pet(95)
# pet.rest()
# print(pet.energy)

# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def info(self):
#         return f'{self.name} is {self.age} years old'
#
#     def make_sound(self):
#         return '...'
#
# class Cat(Animal):
#     def pur(self):
#         return 'Purr'
#     def make_sound(self):
#         return 'Meow'
#
# class Dog(Animal):
#     def make_sound(self):
#         return 'Woof'
#     def fetch(self):
#         return 'Fetching a ball'
#     def info(self):
#         return super().info() + ',dog'
# class Bird(Animal):
#     def __init__(self, name, age,can_fly):
#         super().__init__(name, age)
#         self.can_fly = can_fly
#     def fly(self):
#         if self.can_fly:
#             return 'Flying'
#         return 'Cannot fly'
# bird = Bird('Kiwi',2,False)
#
# # print(Dog('Rex',3).make_sound())
# # print(Cat('Mia',2).make_sound())
# # dog = Dog('Rex',3)
# # print(dog.info())
# animals = [Dog('Rex',3),Cat('Mia',2)]
# for animal in animals:
#     print(animal.make_sound())

# class Bell:
#     def make_sound(self):
#         return 'Ding'
# class Robot:
#     def make_sound(self):
#         return 'Beep'
# for item in [Bell(), Robot()]:
#     print(item.make_sound())

print('TASK 1')
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        if self.pages > 300:
            return True
        return False
book1 = Book('Python', 'Ann', 300)
book2 = Book('Python', 'Ann', 301)
print(book1.info())
print(book2.info())
print(book1.is_long())
print(book2.is_long())

print('TASK 2')
class Counter:
    def __init__(self,start = 0):
        self.value = start
    def increase(self,step = 1):
        self.value += step
        return self.value
    def reset(self):
        self.value = 0

counter1 = Counter(10)
counter1.increase(3)
print(counter1.value)
counter1.reset()
print(counter1.value)
counter2 = Counter()
print(counter2.value)


print('TASK 3')
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def info(self):
        return f"Title: {self.title}, Author: {self.author}, Pages: {self.pages}"
    def is_long(self):
        if self.pages > 300:
            return True
        return False
def long_titles(books):
    return [book.title for book in books if book.pages > 300]
books = [Book("A", "X", 300), Book("B", "Y", 400)]
print(long_titles(books))
print(long_titles([]))

print('TASK 4')
class Pet:
    def __init__(self, name, energy=50):
        self.name = name
        self._energy = self._clamp(energy)

    def _clamp(self, value):
        return max(0, min(100, value))

    @property
    def energy(self):
        return self._energy

    def rest(self):
        self._energy = self._clamp(self._energy + 20)
        return self._energy

    def play(self):
        self._energy = self._clamp(self._energy - 15)
        return self._energy

print(Pet("Milo", 95).rest())
print(Pet("Milo", 5).play())

print('TASK 5')
class Wallet:
    def __init__(self, balance = 0):
        self._balance = max(balance,0)
    @property
    def balance(self):
        return self._balance
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False
    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        return True

w = Wallet(100)
print(w.withdraw(120))
print(w.balance)
print(w.withdraw(30))
print(w.balance)
print(w.deposit(50))
print(w.balance)
print(w.deposit(-1))

print('TASK 6')
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def make_sound(self):
        return '...'
    def info(self):
        return f'{self.name} is {self.age} years old'
class Dog(Animal):
    def make_sound(self):
        return 'Woof'
class Cat(Animal):
    def make_sound(self):
        return 'Meow'
class Bird(Animal):
    def __init__(self, name, age,can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly
    def fly(self):
        if self.can_fly:
            return 'Flying'
        return ('Cannot fly')
    def make_sound(self):
        return 'Chirp'


print(Bird("Kiwi", 2, False).fly())
print(Bird("Rio", 1, True).fly())

print('TASK 7')
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def make_sound(self):
        return '...'
    def info(self):
        return f'{self.name} is {self.age} years old'
class Dog(Animal):
    def make_sound(self):
        return 'Woof'
class Cat(Animal):
    def make_sound(self):
        return 'Meow'

def sound_report(animals):
    return [f'{animal.name}: {animal.make_sound()}' for animal in animals]
list = [Dog("Rex", 3), Cat("Mia", 2)]
print(sound_report(list))

print('TASK 8')
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def make_sound(self):
        return '...'
    def info(self):
        return f'{self.name} is {self.age} years old'
class Dog(Animal):
    def make_sound(self):
        return 'Woof'
class Cat(Animal):
    def make_sound(self):
        return 'Meow'
class Bird(Animal):
    def __init__(self, name, age,can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly
    def fly(self):
        if self.can_fly:
            return 'Flying'
        return ('Cannot fly')
def sound_report(animals):
    return [f'{animal.name}: {animal.make_sound()}' for animal in animals]

class Shelter:
    def __init__(self):
        self._animals = []
    def add(self, animal):
        self._animals.append(animal)
    def names(self):
        return [animal.name for animal in self._animals]
    def sounds(self):
        return sound_report(self._animals)
    def remove(self,name):
        for i in range(len(self._animals)):
            if self._animals[i].name == name:
                self._animals.pop(i)
                return True
        return False

shelter = Shelter()
print(shelter._animals)
shelter.add(Dog("Rex", 3))
shelter.add(Cat("Mia", 2))
print(shelter.names())
print(shelter.remove("Rex"))
print(shelter.names())
print(shelter.remove("Rex"))

print('TASK 9')
import math
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius * self.radius
def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total

shapes = [Rectangle(3,4),Circle(1)]
print(Rectangle(3, 4).area())
print(Circle(1).area())
print(total_area(shapes))

print('TASK 10')
class Ticket:
    total = 0
    def __init__(self,name):
        self.name = name
        Ticket.total += 1
    @classmethod
    def from_text(cls, text):
        return cls(text.strip())
    @staticmethod
    def valid_name(text):
        if text.strip():
            return True
        return False
t1 = Ticket.from_text(" Mia ")
t2 = Ticket("Alex")

print(t1.name)
print(Ticket.total)
print(Ticket.valid_name(" Mia "))
print(Ticket.valid_name("   "))


