#h1
class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = max(0,price)
    @property
    def price(self):
        return self._price

    def discount(self,percent):
        if 0 <= percent <= 100:
            self._price *= 1-percent / 100
            return True
        return False
p = Product("Samsung", 5000)
print(p.discount(20), p.price)
print(p.discount(777), p.price)
print(Product("Free", -50).price)


#h2
class Timer:
    def __init__(self, seconds=0):
        self.seconds = max(0, seconds)

    def tick(self, step=1):
        self.seconds = max(0, self.seconds - step)
        return self.seconds

    def is_done(self):
        return self.seconds == 0

t1 = Timer(7)
t2 = Timer(10)
t1.tick(3)
t2.tick(10)
print(t1.seconds, t1.is_done())
print(t2.seconds, t2.is_done())

#h3
class Course:
    def __init__(self, title):
        self.title = title
        self._students = []

    def enroll(self, name):
        if name.strip() and name not in self._students:
            self._students.append(name)
            return True
        return False

    def count(self):
        return len(self._students)


c1 = Course("Python")
c2 = Course("Math")
print(c1.enroll("Katya"))
print(c1.enroll("Katya"))
print(c1.enroll("   "))
print(c1.count(), c2.count())

#h4
class Email:
    def send(self, message):
        return f"Email: {message}"
class SMS:
    def send(self, message):
        return f"SMS: {message}"
def notify_all(channels, message):
    return [channel.send(message) for channel in channels]
print(notify_all([Email(), SMS()], "Hello!"))


#h5
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300


class Library:
    def __init__(self):
        self._books = []

    def add(self, book):
        self._books.append(book)

    def find(self, title):
        for book in self._books:
            if book.title == title:
                return book
        return None

    def long_titles(self):
        return [book.title for book in self._books if book.is_long()]

b1 = Book("Short", "Ann", 200)
b2 = Book("Long", "Bob", 450)
lib = Library()
lib.add(b1)
lib.add(b2)
found = lib.find("Long")
print(found.info() if found else None)
print(lib.find("Missing"))
print(lib.long_titles())

#h6
from abc import ABC, abstractmethod
class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass

class TextExporter(Exporter):
    def export(self, rows):
        return "\n".join(rows)

class CsvExporter(Exporter):
    def export(self, rows):
        return ",".join(rows)

exporters = [TextExporter(), CsvExporter()]
rows = ["a", "b", "c"]

for exp in exporters:
    print(exp.export(rows))
    print(exp.export([]))