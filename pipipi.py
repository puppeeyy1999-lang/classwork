# #9
# n = int(input())
# dict = []
# count = 0
# for _ in range(n):
#     name, score = input().split()
#     dict.append({'name': name, 'score': int(score)})
# for x in dict:
#     if x['score'] >= 60:
#         count +=1
#         print(x['name'])
# print(count)

# #10
# n = int(input())
# dict = {}
# for _ in range(n):
#     course, student, score = input().split()
#     if course not in dict:
#         dict[course] = [int(score), 1]
#     else:
#         dict[course] = [dict[course][0]+int(score), dict[course][1]+1]
# for key, value in dict.items():
#     print(f'{key} {value[1]} {(value[0]/value[1]):.1f}')


# #11
# n = int(input())
# dict = {}
# for _ in range(n):
#     id, name, score = input().split()
#     dict[id] = {'name': name, 'score': int(score)}
# id, score = input().split()
# if id in dict:
#     dict[id]['score'] = int(score)
# else:
#     print('Unknown id')
# for key,value in dict.items():
#     print(key, value['name'],value['score'])


# #12
# name = input()
# year = int(input())
# city = input()
# dict = {}
# dict['name'] = name
# dict['year'] = year
# dict['city'] = city
# dict['year'] = year + 1
# print(dict)

# #14
# res = [x.lower() for x in input().split()]
# dict = {}
# for x in res:
#     if x not in dict:
#         dict[x] = res.count(x)
# print(dict)

# #13
# n = int(input())
# dict = {}
# total = 0
# pes = []
# for _ in range(n):
#     z = input().split()
#     dict[z[0]] = int(z[1])
# for key,value in dict.items():
#     total = total + value
#     if value > 100:
#         pes.append(key)
# print(total)
# print(*pes)

# #15
# n = int(input())
# dict= {}
# for _ in range(n):
#     z = input().split()
#     if z[1] not in dict:
#         dict[z[1]] = []
#     dict[z[1]].append(z[0])
# print(dict)

# #16
# a = {"pen": 2, "book": 1}
# b = {"book":3, "bag": 5}
# pipi = a.copy()
# for key, value in b.items():
#     pipi[key] = pipi.get(key,0) + value
# print(pipi)

# #17
# n = int(input())
# dict = {}
# for _ in range(n):
#     z = input().split()
#     dict[z[0]] = [x for x in z[1:]]
# for key,value in dict.items():
#     if len(value) > 0:
#         print(key,max(value))
#     else:
#         print('No grades')

# #18
# s = [x.lower() for x in input().split()]
# dict = {}
# maxi = 0
# for word in s:
#     if word not in dict:
#         dict[word] = s.count(word)
# for key,value in dict.items():
#     if value > maxi:
#         maxi = value
#         best = key
# print(best, maxi)

# #19
# n = int(input())
# dict = {}
# count = 0
# repeat = []
# for _ in range(n):
#     z = input().split()
#     a,b = int(z[0]),int(z[1])
#     tuple = (a,b)
#     if tuple not in dict:
#         dict[tuple] = 1
#         count += 1
#     else:
#         dict[tuple] += 1
#         if tuple not in repeat:
#             repeat.append(tuple)
# print(count)
# for tuple in repeat:
#     print(tuple, dict[tuple])

# #20
# d = {'a': 1, 'b': 2}
# view = d.keys()
# snapshot = list(view)
# d['c'] = 3
# del d['a']
# print(list(view))
# print(snapshot)

# #21
# a = {"Mon": ["Math"], "Tue": ["Python"]}
# b = {k: v.copy() for k, v in a.items()}
# day, subject = input().split()
# b[day].append(subject)
# print(a)
# print(b)

# #22
# n = int(input())
# dict = {}
# total = 0
# for _ in range(n):
#     sp = input().split()
#     if sp[0] not in dict:
#         dict[sp[0]] = int(sp[1]) * int(sp[2])
#     else:
#         dict[sp[0]] += int(sp[1]) * int(sp[2])
# for k, v in dict.items():
#     total += v
#     print(k, v)
# print(f'Total: {total}')


# #23
# s = input().split()
# dict = {}
# for w in s:
#     if tuple(sorted(w)) not in dict:
#         dict[tuple(sorted(w))] = []
#     dict[tuple(sorted(w))].append(w)
# for k, v in dict.items():
#     if len(v) > 1:
#         print(v)

# #24
# n = int(input())
# dict = {}
# for _ in range(n):
#     z = input().split()
#     dict[z[0]] = [int(x) for x in z[1:]]
# overall,count = 0,0
# for key,value in dict.items():
#     if value:
#         print(f'{key} {(sum(value)/len(value)):.1f}')
#     else:
#         print(f'{key} No grades')
#     overall += sum(value)
#     count +=1
# print(f'Overall:{(overall/count):.1f}')

# #25
# students = {}
#
# while True:
#     print('1 - Add student')
#     print('2 - Add grade')
#     print('3 - Report')
#     print('0 - Exit')
#     command = input('Command: ').strip()
#
#     if command == '0':
#         print('Bye')
#         break
#
#     elif command == '1':
#         sid = input('ID: ').strip()
#         name = input('Name: ').strip()
#         if sid == '' or name == '':
#             print('ID and name must not be empty')
#         elif sid in students:
#             print('Duplicate ID')
#         else:
#             students[sid] = {'name': name, 'scores': []}
#             print('Student added')
#
#     elif command == '2':
#         sid = input('ID: ').strip()
#         if sid not in students:
#             print('Unknown ID')
#         else:
#             score = int(input('Score (0-100): '))
#             if score < 0 or score > 100:
#                 print('Invalid score')
#             else:
#                 students[sid]['scores'].append(score)
#                 print('Grade added')
#
#     elif command == '3':
#         if len(students) == 0:
#             print('No students')
#         else:
#             for sid, record in students.items():
#                 scores = record['scores']
#                 if len(scores) == 0:
#                     print(sid, record['name'], 'No grades')
#                 else:
#                     total = 0
#                     for x in scores:
#                         total += x
#                     print(sid, record['name'], f'{total / len(scores):.1f}')
#
#     else:
#         print('Unknown command')
