# res = [int(input()) for i in range(5)]
# print(min(res),max(res),sum(res))
#
#
# res = [0 if x < 0 else x for x in res]
# print(res)
#
# pes = res[::]
# for i in range(len(res)):
#     res[i] = pes[len(res)-1-i]
# print(res)
# a = input().split()
# res = [x for x in a if len(x)>5]
# print(res)

# a = input().split()
# b = input().split()
# a.extend(b)
# a = [int(i) for i in a]
# print(a)
# for i in range(len(a)-1):
#     min = i
#     for j in range(i+1,len(a)):
#         if a[j] < a[min]:
#             min = j
#     a[i],a[min] = a[min],a[i]
#     print(a)
# print(a)

# list1 =[int(i) for i in input().split()]
# list2 = [int(i) for i in input().split()]
# result = []
# i = 0
# j = 0
#
# while i < len(list1) and j < len(list2):
#     if list1[i] < list2[j]:
#         result.append(list1[i])
#         i += 1
#     else:
#         result.append(list2[j])
#         j += 1
#
# while i < len(list1):
#     result.append(list1[i])
#     i += 1
#
# while j < len(list2):
#     result.append(list2[j])
#     j += 1
#
# print(result)


# reading_list = []
#
# print("Enter your initial reading list (type 'done' when finished):")
# while True:
#     book = input("Enter book title: ").strip()
#     if book.lower() == 'done':
#         break
#     if book:
#         reading_list.append(book)
#
# print("\nCurrent reading list:")
# for i, book in enumerate(reading_list):
#     print(f"  {i}: {book}")
# print("-" * 30)
#
# new_book = input("Enter the title of the book you want to add: ").strip()
#
# existing_lower = [book.lower() for book in reading_list]
#
# if new_book.lower() in existing_lower:
#     print(f"Error: The book '{new_book}' is already in the list!")
# else:
#     reading_list.append(new_book)
#     print(f"Book '{new_book}' successfully added.")
#
# print("-" * 30)
# old_index = int(input("Enter the current index of the book to move: "))
# new_index = int(input("Enter the new index for this book: "))
#
# if 0 <= old_index < len(reading_list) and 0 <= new_index < len(reading_list):
#     moved_book = reading_list.pop(old_index)
#     reading_list.insert(new_index, moved_book)
#     print(f"Book '{moved_book}' moved from index {old_index} to index {new_index}.")
# else:
#     print("Error: Invalid indices!")
#
# print("\nFinal reading list:")
# for i, book in enumerate(reading_list):
#     print(f"  {i}: {book}")



import random


def draw_colored_matrix(size=50):
    # ANSI коды цветов
    colors = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]
    reset = "\033[0m"

    for i in range(size):
        for j in range(size):
            num = random.randint(0, 9)
            color = random.choice(colors)
            print(f"{color}{num}{reset}", end=" ")
        print()


draw_colored_matrix(70)
