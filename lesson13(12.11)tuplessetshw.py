# # 13.1
# point = (3, -2)
# x, y = point
# new = (x+2,y-1)
# print(f'x:{x} y:{y}')
# print(f'Moved:{new}. Original:{point}.')
#
# # 13.2
# given = [('Amina',82), ('Boris', 57), ('Dina',91)]
# list60 = [x[0] for x in given if x[1] > 60]
# print(list60)
#
# # 13.3
# maxi = 0
# for x in given:
#     if x[1] > maxi:
#         maxi = x[1]
#         z = x[0]
# print(f'{z} {maxi}')


# # 13.4
# visits = ["ann", "bob", "ann","eve", "bob"]
# print(f'Visits: {len(visits)}')
# print(f'Distinct: {len(set(visits))}')
# print(f'Extra: {len(visits) -len(set(visits))}')
# print(f'Sorted names: {sorted(set(visits))}')



# # 13.5
# python_club = {"ann", "bob", "dan"}
# design_club = {"bob", "eve"}
# either = python_club | design_club
# both = python_club & design_club
# python_only = python_club - design_club
# design_only = design_club - python_club
# one_club = python_club ^ design_club
# print(f"Either: {sorted(either)}")
# print(f"Both: {sorted(both)}")
# print(f"Python only: {sorted(python_only)}")
# print(f"Design only: {sorted(design_only)}")
# print(f"Exactly one: {sorted(one_club)}")


# # 13.6
# required = {'python','git'}
# entered = set(x.lower() for x in input().split())
# print(f'Ready: {entered <= required}')
# print(f'Missing: {required - entered}')
# print(f'Extra:{entered - required}')


# # 13.7
# names = ["ann", "bob", "ann", "cy", "bob"]
# seen = set()
# result = []
# for name in names:
#     if name not in seen:
#         seen.add(name)
#         result.append(name)
# print(result)

# # 13.8
# raw = [" Python","SQL","python",""," "," Git"]
# rawnew = set([x.strip().lower() for x in raw if x.strip()])
# print(sorted(rawnew))
# print(len(rawnew))

# # 13.9
# a={"ann","bob"}
# b={"bob","cy"}
# c={"bob","dan"}
# exactlyone = [*sorted(a-b-c),*sorted(b-c-a),*sorted(c-a-b)]
# allthree = sorted(a&b&c)
# print('Exactly one:', *exactlyone)
# print('All three:', *allthree)

# # 13.10
# registered = {'ann', 'bob', 'cy', 'dan'}
# logs = [
#     (' Python ', 'Ann'), ('python', 'BOB'),
#     ('Data', 'bob'), ('data', 'Cy'),
#     ('python', 'ann'), ('data', 'Eve')
# ]
#
# python_attendees = set()
# data_attendees = set()
# all_attended = set()
#
# for topic, name in logs:
#     norm_topic = topic.strip().lower()
#     norm_name = name.strip().lower()
#
#     all_attended.add(norm_name)
#
#     if norm_topic == 'python':
#         python_attendees.add(norm_name)
#     elif norm_topic == 'data':
#         data_attendees.add(norm_name)
#
# attended_list = sorted(all_attended)
# both_topics = sorted(python_attendees & data_attendees)
# exactly_one = sorted(python_attendees ^ data_attendees)
# absent = sorted(registered - all_attended)
# unexpected = sorted(all_attended - registered)
# unique_visitors = len(all_attended)
#
# print(f"Attended: {attended_list}")
# print(f"Both: {both_topics}")
# print(f"Exactly one: {exactly_one}")
# print(f"Absent: {absent}")
# print(f"Unexpected: {unexpected}")
# print(f"Unique visitors: {unique_visitors}")

# #homework1core
# values = (8,3,8,1,5)
# print(values[0], values[-1])
# print(values[1:4])
# print(values.count(8))
# print(values.index(1))
#
# #homework2core
# text = 'red blue red green blue'
# text = text.split()
# print(f'Total: {len(text)}',end=' ')
# print(f'Distinct: {len(set(text))}')'
# print(f'sorted(set(text))

# #homework3core
# res = {'ann','bob'}
# res.add('cy')
# res.update(['bob','dan'])
# res.discard('eve')
# res.remove('ann')
# print(sorted(res))

# #hw4
# a={"python","git","sql"};
# b={"git","sql","linux"};
# c={"git","web"}
# print(sorted(a&b&c))
# print(sorted(a-b-c))

# #hw5
# a = set(input().split())
# b = set(input().split())
# shared = len(sorted(a&b))
# combined = len(sorted(a|b))
# if combined == 0:
#     print(f'Score:{100}%')
# else:
#     score = 100*shared/combined
#     print(f'Score: {score:.1f}%')
# print(sorted(a&b))

#hw6
# bookings = [(1,2), (1,3), (1,2), (2,1), (1,3), (1,3)]
# unique_seats = set(bookings)
#
# repeated_ids = 0
# for seat in unique_seats:
#     if bookings.count(seat) > 1:
#         repeated_ids += 1
#
# print(f'Unique seats: {len(unique_seats)}')
# print(f'Repeated IDs: {repeated_ids}')
# print(f'Extra records: {len(bookings) - len(unique_seats)}')

