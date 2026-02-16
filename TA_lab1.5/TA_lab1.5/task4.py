my_list = [6,5,4,3,2,1,0]
print(my_list)

print("Виалення дублікатів")
seen = set()
unique_list = []
for item in my_list:
    if item not in seen:
        unique_list.append(item)
        seen.add(item)
print(unique_list)

print("Парні числа")
for num in my_list:
    if num % 2 == 0:
        print(num)

print("Кортеж з перших п'яти мінімальних чисел")
sorted_list = sorted(my_list)
min_tuple = tuple(sorted_list[:5])
print(min_tuple)

print("Словники позиція-значення")
my_dict= dict(enumerate(my_list))
print(my_dict)

print("Статистика")
print("Кількість елементів:", len(my_list))

seen2 = set()
dup = []
for item in my_list:
    if item in seen2:
        dup.append(item)
    else:
        seen2.add(item)
print("Вивести дублікати:", dup)

print("Виводимо мінімальне та максимальне значення:", min(my_list), max(my_list))