

# x, y = input().split()
# tuplet = (int(x), int(y))
# print(f'Point: {tuplet}')
# print(f'First: {tuplet[0]}')
# print(f'Second: {tuplet[1]}')
# print(f'Reversed:{tuplet[::-1]}')


# x, y, z, v = input().split()
# org = (int(x),int(y))
# move = (int(x)+int(z),int(y) + int(v))
# print(f'Original:{org}')
# print(f'Moved:{move}')


# n = int(input())
# res = []
# for i in range(n):
#     z = input().split()
#     tuplet = (z[0], int(z[1]))
#     res.append(tuplet)
# passed = [x[0] for x in res if x[1] > 60]
# print(f'Passed:{passed}')

# n = int(input())
# maxi = 0
# for i in range(n):
#     res = input().split()
#     z, v = res[0], int(res[1])
#     if v > maxi:
#         maxi = v
#         p = z
# print(f'Best: {p} {maxi}')


# visits = input().split()
# print(f'Visits: {len(visits)}')
# print(f'People: {len(set(visits))}')
# print(f'Extra visits: {len(visits) -len(set(visits))}')
# print(f'Names: {sorted(set(visits))}')


# org = set(input().split())
# org.add(input())
# org.update(input().split())
# org.discard(input())
# org.remove(input())
# print(f'Guests:{sorted(org)}')

# a = set(input().split())
# b = set(input().split())
# print(f'Either:{sorted(a|b)}')
# print(f'Both:{sorted(a|b)}')
# print(f'A only:{sorted(a-b)}')
# print(f'B only:{sorted(b-a)}')
# print(f'Exactly one;{sorted(a^b)}')

# required = set(input().split())
# entered = set(x.lower() for x in input().split())
# print(f'Ready: {entered <= required}')
# print(f'Missing: {sorted(required - entered)}')
# print(f'Extra:{sorted(entered - required)}

# names = input().split()
# seen = set()
# result = []
# for name in names:
#     if name not in seen:
#         seen.add(name)
#         result.append(name)
# print(f'Unique:{result}')
# print(f'Original:{names}')

# bookings = []
# n = int(input())
# for i in range(n):
#     z = input().split()
#     tuplet = (int(z[0]), int(z[1]))
#     bookings.append(tuplet)
# unique_seats = set(bookings)
# repeated_ids = []
# for seat in unique_seats:
#     if bookings.count(seat) > 1:
#         repeated_ids.append(seat)
#
# print(f'Unique seats: {len(unique_seats)}')
# print(f'Repeated IDs: {repeated_ids}')
# print(f'Extra records: {len(bookings) - len(unique_seats)}')



# registered = set(input().split())
# n = int(input())
# logs = []
# for i in range(n):
#     z = input().split()
#     tuplet = (z[0],z[1])
#     logs.append(tuplet)
# python_attendees = set()
# data_attendees = set()
# all_attended = set()
#
# for topic, name in logs:
#     norm_topic = topic.strip().lower()
#     norm_name = name.strip().lower()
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


# n = int(input())
# values = tuple([int(i) for i in input().split()])
# z = int(input())
# print(z)
# print(f'Ends {values[0],values[-1]}')
# print(f'Middle:{values[1:4]}')
# print(f'Count:{values.count(z)}')
# print(f'First index:{values.index(z)}')
# print(f'Original:{values}')

# n = int(input())
# res = []
# topscore = 0
# pes = []
# for i in range(n):
#     z = input().split()
#     tuplet = (z[0], int(z[1]))
#     res.append(tuplet)
# for x in res:
#     if x[1] > topscore:
#         topscore = x[1]
# for x in res:
#     if x[1] == topscore:
#         pes.append(x[0])
# print(f'Top score: {topscore}')
# print(f'Top students:{pes}')

#
# res = set(input().split())
# n = int(input())
# for i in range(n):
#     a, b = map(str, input().split())
#     if a == 'ADD':
#         res.add(b)
#     elif a == 'DISCARD':
#         res.discard(b)
#     elif a == 'REMOVE':
#         res.remove(b)
#     elif a == 'HAS':
#         print(f'HAS green:{b in res}')
# print(f'Final:{res}')



# a = set(input().split())
# b = set(input().split())
# shared = len(sorted(a&b))
# combined = len(sorted(a|b))
# if combined == 0:
#     print(f'Score:{100}%')
# else:
#     score = 100*shared/combined
#     print(f'Score: {score:.1f}%')
# print(f'Common: {sorted(a&b)}')


# a = set(input().split())
# b = set(input().split())
# c = set(input().split())
# print(f'ALl three:{sorted(a&b&c)}')
# print(f'Only A: {sorted(a-b-c)}')


# n = int(input())
# routes = set()
# duplicates = 0
#
# for i in range(n):
#     a, b = input().split()
#     route = tuple(sorted((a, b)))
#     if route in routes:
#         duplicates += 1
#     else:
#         routes.add(route)
#
# print("Routes:", sorted(routes))
# print("Duplicates:", duplicates)



# n = int(input())
# best = None
#
# for i in range(n):
#     name, x, y = input().split()
#     dist = abs(int(x)) + abs(int(y))
#     if best is None or dist > best[1]:
#         best = (name, dist)
#
# print("Farthest:", best[0])
# print("Distance:", best[1])


# n = int(input())
# groups = [set(input().split()) for i in range(n)]
# any_group = set.union(*groups)
# every_group = set.intersection(*groups)
# print("Any:", sorted(any_group))
# print("Every:", sorted(every_group))




# a, b = map(int, input().split())
# seen = set(map(int, input().split()))
#
# missing = [x for x in range(a, b + 1) if x not in seen]
#
# print("Missing:", missing)
# print("Count:", len(missing))


# a = set(input().split())
# b = set(input().split())
# c = set(input().split())
#
# in_two_or_more = (a & b) | (a & c) | (b & c)
# exactly_one = (a | b | c) - in_two_or_more
# all_three = a & b & c
#
# print("Exactly one:", sorted(exactly_one))
# print("All three:", sorted(all_three))



# n = int(input())
# sessions = []
# for _ in range(n):
#     name, start, end = input().split()
#     sessions.append((name, int(start), int(end)))
#
# overlaps = []
# for i in range(n):
#     name1, s1, e1 = sessions[i]
#     for j in range(i + 1, n):
#         name2, s2, e2 = sessions[j]
#         if s1 < e2 and s2 < e1:
#             overlaps.append((name1, name2))
#
# print("Overlaps:", overlaps)


# line = input()
# tags = {t.strip().lower() for t in line.split(",") if t.strip()}
#
# print("Tags:", sorted(tags))
# print("Count:", len(tags))


# required = set(input().lower().split())
# optional = set(input().lower().split())
# known = set(input().lower().split())
#
# missing = sorted(required - known)
# has_optional = bool(optional & known)
# ready = not missing and has_optional
#
# print("Ready:", ready)
# print("Missing:", missing)
# print("Has optional:", has_optional)


# registered = set(input().lower().split())
# n = int(input())
#
# log = []
# python = set()
# data = set()
# web = set()
#
# for i in range(n):
#     course, name = input().lower().split()
#     log.append((course, name))
#     if course == "python":
#         python.add(name)
#     elif course == "data":
#         data.add(name)
#     elif course == "web":
#         web.add(name)
#
# attended = python | data | web
# at_least_two = (python & data) | (python & web) | (data & web)
# all_three = python & data & web
# exactly_one = attended - at_least_two
#
# print("Attended:", sorted(attended))
# print("At least two:", sorted(at_least_two))
# print("All three:", sorted(all_three))
# print("Exactly one:", sorted(exactly_one))
# print("Absent:", sorted(registered - attended))
# print("Unregistered:", sorted(attended - registered))

