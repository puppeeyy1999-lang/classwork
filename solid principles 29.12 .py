# class Shelter:
#     def __init__(self):
#         self._animals = []
#     def add(self, animal):
#         self._animals.append(animal)
#     def roster(self):
#         names = [animal.name() for animal in self._animals]
#         return ','.join(names)
# def format_rosters(names):
#     return ','.join(names)
# names = ["Rex",'Mia']
# print(format_rosters(names))

# def sound(kind):
#     if kind == 'dog':
#         return ' Woof'
#     elif kind == 'cat':
#         return 'Meow'
#     raise ValueError(kind)
#
# def sound_report(kinds):
#     return [sound(kind) for kind in kinds]


# class Dog:
#     def make_sound(self):
#         return 'Woof'
# class Duck:
#     def make_sound(self):
#         return ('Quack')
#
# def sound_report(animals):
#     return [a.make_sound() for a in animals]


# class Bird:
#     def fly(self):
#         return 'I fly'
# class Penguin(Bird):
#     def fly(self):
#         raise NotImplementedError
# def launch(bird: Bird):
#     return bird.fly().upper()



from abc import ABC, abstractmethod
from typing import Protocol


#Single Responsibility

def door_list(names):
    # sorted() builds a new list, so the arrival order is not changed
    return ", ".join(sorted(name.upper() for name in names))


#Open/Closed

class Dog:
    def make_sound(self):
        return "Woof"


class Duck:
    def make_sound(self):
        return "Quack"


class Rooster:
    def make_sound(self):
        return "Cock-a-doodle-doo"


def sound_report(animals):
    return [a.make_sound() for a in animals]


#Liskov Substitution

class Bird(ABC):
    @abstractmethod
    def move(self) -> str: ...


class Pigeon(Bird):
    def move(self):
        return "I fly"


class Penguin(Bird):
    def move(self):
        return "I swim"


class Ostrich(Bird):
    def move(self):
        return "I run"


#Interface Segregation

class Cleaner(Protocol):
    def clean(self) -> str: ...


class Walker(Protocol):
    def walk(self, name: str) -> str: ...


class Robot:
    def clean(self) -> str:
        return "Clean"


class Volunteer:
    def walk(self, name: str) -> str:
        return f"Walking {name}"


def tidy(helper: Cleaner) -> str:
    return helper.clean()


def walk_dog(helper: Walker, name):
    return helper.walk(name)


#Dependency Inversion

class Notifier(Protocol):
    def send(self, text: str) -> None: ...


class Adoption:
    def __init__(self, channel: Notifier):
        self.channel = channel

    def announce(self, name):
        self.channel.send(f"{name} is home!")


class Board:
    def __init__(self):
        self.posts = []  # each board has its own list

    def send(self, text):
        self.posts.append(f"News: {text}")


#Mini-project

class Outbox:
    def __init__(self):
        self.messages = []

    def send(self, text):
        self.messages.append(text)


class Registry:
    def __init__(self, names):
        self._names = list(names)  # copy: the caller's list stays unchanged

    def take(self, name):
        if name not in self._names:
            return False
        self._names.remove(name)
        return True

    def names(self):
        return list(self._names)


def home_text(name):
    return f"{name} is home!"


class Rescue:
    def __init__(self, registry, channel: Notifier):
        self.registry = registry
        self.channel = channel

    def adopt(self, name):
        if not self.registry.take(name):
            return False
        self.channel.send(home_text(name))
        return True