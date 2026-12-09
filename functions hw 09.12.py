
# #15.4
# def is_valid_score(score):
#     return 0 <= score <= 100
# print(is_valid_score(100))
# print(is_valid_score(0))


# #15.5
# def average(scores):
#     if not scores:
#         return None
#     return sum(scores) / len(scores)
# print(average([80,100]))
# print(average([]))

# #15.6
# def count_words(text):
#     words = [w.lower() for w in text.strip().split()]
#     dict = {}
#     for word in words:
#         if word not in dict:
#             dict[word] = 0
#         dict[word] += 1
#     return dict
# print(count_words(input("Enter a text: ").strip()))

# #15.7
# def with_bonus(scores,bonus):
#     result = []
#     for score in scores:
#         result.append(min(score+bonus,100))
#     return result
# print(with_bonus([80,98],5))


# #15.8
# def summary(scores):
#     if not scores:
#         return f"count {len(scores)}, average None, highest None"
#     return f'count {len(scores)}, average {sum(scores) / len(scores)}, highest {max(scores)}'
# print(summary([int(i) for i in input().split()]))

# #mini project
# def show_student(students, sid):
#     rec = find_student(students, sid)
#     print('Unknown ID' if rec is None else rec['name'])
# def average(scores):
#     if not scores:
#         return None
#     return sum(scores) / len(scores)
#
#
# def add_student(students, sid, name):
#     sid = sid.strip()
#     name = name.strip()
#     if not sid or not name or sid in students:
#         return False
#     students[sid] = {'name': name, 'scores': []}
#     return True
#
#
# def add_grade(students, sid, score):
#     if sid not in students:
#         return False
#     if not (0 <= score <= 100):
#         return False
#     students[sid]['scores'].append(score)
#     return True
#
#
# def report(students):
#     if not students:
#         print('No students yet.')
#         return
#
#     for sid, info in students.items():
#         name = info['name']
#         scores = info['scores']
#         avg = average(scores)
#         scores_text = ', '.join(str(s) for s in scores) if scores else 'no grades'
#         avg_text = f'{avg:.2f}' if avg is not None else 'N/A'
#         print(f'{sid}: {name} | scores: [{scores_text}] | avg: {avg_text}')
#
#
# def main():
#     students = {}
#
#     while True:
#         print('1 - Average scores')
#         print('2 - Add a grade')
#         print('3 - Add student')
#         print('4 - Report')
#         print('5 - Exit')
#
#         choice = input('Choose an option: ').strip()
#
#         if choice == '1':
#             if not students:
#                 print('No students yet.')
#             else:
#                 for sid, info in students.items():
#                     avg = average(info['scores'])
#                     avg_text = f'{avg:.2f}' if avg is not None else 'no grades'
#                     print(f"{info['name']} ({sid}): {avg_text}")
#
#         elif choice == '2':
#             raw = input('Enter sid and score (e.g. s01 90): ').strip().split()
#             if len(raw) != 2 or not raw[1].isdigit():
#                 print('Invalid input. Enter sid and numeric score.')
#                 continue
#             sid, score = raw[0], int(raw[1])
#
#             if add_grade(students, sid, score):
#                 print('Grade added.')
#             else:
#                 print('Failed to add grade (check ID or score 0-100).')
#
#         elif choice == '3':
#             raw = input('Enter sid and name (e.g. s01 Mia): ').strip().split()
#             if len(raw) != 2:
#                 print('Invalid input. Enter sid and name.')
#                 continue
#             sid, name = raw
#
#             if add_student(students, sid, name):
#                 print('Student added.')
#             else:
#                 print('Failed to add student (empty field or duplicate ID).')
#
#         elif choice == '4':
#             report(students)
#
#         elif choice == '5':
#             print('Bye!')
#             break
#
#         else:
#             print('Unknown option.')
# main()
#  #15.1
# def to_celsius(fahrenheit):
#     return (fahrenheit - 32) * 5 / 9
#
# #15.2
# def count_positive(nums):
#     count = 0
#     for n in nums:
#         if n > 0:
#             count += 1
#     return count
#
# #15.3
# def greeting(name, prefix="Hello"):
#     return f'{prefix}, {name}!'
#
# #15.4
# def is_prime(n):
#     if n < 2:
#         return False
#     i = 2
#     while i * i <= n:
#         if n % i == 0:
#             return False
#         i += 1
#     return True
#
# #15.5
# def merge_counts(a, b):
#     result = dict(a)
#     for key, value in b.items():
#         result[key] = result.get(key, 0) + value
#     return result

