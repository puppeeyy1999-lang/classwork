# #14.1
# dict = {'name':'renat','city':'ufa','year':2026}
# print(dict['name'])
# print(dict['city'])
# dict['city'] = 'kazan'
# dict['course'] = 'python'
# for key, value in dict.items():
#     print(key, value)

# #14.2
# products ={'carrot':80,'apple':70,'milk':90}
# name = input('Product:').strip().lower()
# print(products.get(name, 'Not found'))


# #14.3
# pocket = {'pen':5,'book':0,'bag':3}
# total = 0
# for key,value in pocket.items():
#     total += value
#     if value == 0:
#         empty = key
# print(total, empty)

# #14.4
# word = 'banana'
# counts = {}
# for x in word:
#     counts[x] = counts.get(x, 0) + 1
# print(counts)


# #14.5
# sentence = [x.lower() for x in input().split()]
# counts = {}
# maxi = 0
# if sentence:
#     for word in sentence:
#         if word not in counts:
#             counts[word] = sentence.count(word)
#     for key,value in counts.items():
#         if value > maxi:
#             maxi = value
#             word = key
#     print(word, maxi)
# else:
#     print('No words')

# #14.6
# dict = {'Mia':[84,91], 'Leo':[70,80]}
# dict['Leo'].append(95)
# print(dict['Mia'][1])
# print(dict['Leo'])

# #14.7
# a = [x.lower() for x in input().split()]
# counts = {}
# for x in a:
#     if len(x) not in counts:
#         counts[len(x)] = []
#     counts[len(x)].append(x)
# print(counts)

# #14.8
# dict = {'Mia':[80,100],'Leo':[],'Zoe':[70]}
# overall,count = 0,0
# for value in dict.values():
#     if value:
#         print(f'{(sum(value)/len(value)):.1f}')
#     else:
#         print('No grades')
#     overall += sum(value)
#     count +=1
# print(f'Overall:{(overall/count):.1f}')


# #14.9
#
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

# #14.1
# rec = {'name': 'Mia', 'year': 1}
# rec['year'] = 2
# rec['city'] = 'Kazan'
# print(rec)

# #14.2
# points = {'Ann': 12, 'Bob': 8, 'Cy': 15}
# total = 0
# above = []
# for p, pts in points.items():
#     total += pts
#     if pts > 10:
#         above.append(p)
# print(total, ', '.join(above))

# #14.3
# text = 'Hi hi bye'
# counts = {}
# for w in text.lower().split():
#     counts[w] = counts.get(w, 0) + 1
# print(counts)

# #14.4
# city_of = {'Ann': 'A', 'Bob': 'B', 'Cy': 'A'}
# people_in = {}
# for person, city in city_of.items():
#     if city not in people_in:
#         people_in[city] = []
#     people_in[city].append(person)
# print(people_in)

# #14.5
# a = {'a': 2, 'b': 1}
# b = {'b': 3, 'c': 5}
# merged = a.copy()
# for k, v in b.items():
#     merged[k] = merged.get(k, 0) + v
# print(merged)
# print(a, b)

## 14.6
# for name, scores in {'Mia': [80, 90], 'Leo': []}.items():
#     if len(scores) == 0:
#         print(name, 'No grades')
#     else:
#         best = scores[0]
#         for x in scores:
#             if x > best:
#                 best = x
#         print(name, best)
