# n = int(input())
# dict = {}
# for _ in range(n):
#     ware,product, quan = input().split()
#     if ware not in dict:
#         dict[ware] = {'z':[],'p':[]}
#     dict[ware]['z'].append(product)
#     dict[ware]['p'].append(int(quan))
# for k,v in dict.items():
#     print(k,end= ' ')
#     print(len(v['z']),end= ' ')
#     print(sum(v['p']))

import datetime


class FutureStudent:

    def __init__(self, name, citizenship,exam_results):
        self.name = name
        self.exam_results = exam_results
        self.date_of_birth = None
        self.citizenship = citizenship
        self.education = ""

    def submit_app(self, university, program):
        app = App(self, university, program)
        university.future_student_apps.append(app)
        formatted_time = app.apply_datetime.strftime("%I:%M %p")
        print(f"{self} applied to {university} at {formatted_time}.")

    def ask_about_status(self, university):
        for application in university.future_student_apps:
            if application.student == self:
                print(f"{self.name}'s application to {university.name} is received.")
                return
            print(f"{self.name} has no application in {university.name}.")

    def __str__(self):
        return f"{self.name} from {self.citizenship} {self.exam_results} points"


class App:

    def __init__(self, student, university, program):
        self.student = student
        self.university = university
        self.program = program
        self.apply_datetime = datetime.datetime.now()


class University:

    def __init__(self, name,city,country):
        self.name = name
        self.country = country
        self.city = city
        self.future_student_apps = []

    def __str__(self):
        return f"{self.name}, {self.city}, {self.country}"

    def how_many_apps(self):
        return len(self.future_student_apps)


# somewhere else ============================

student1 = FutureStudent("Mikhail", "Russian Federation", 99)
student2 = FutureStudent("Diego", "Peru", 90)
print(student1)
print(student2)
univer = University("Kazan Federal University", "Kazan", "Russia")
print(univer)

student1.submit_app(univer, "Software Engineering")
student2.submit_app(univer, "Software Engineering")
student2.ask_about_status(univer)
print("Apps Number: " + str(univer.how_many_apps()))