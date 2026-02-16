#Списки
L = [3,1,4,1,5,18,0]
print(L)
items = L[1]
print(items)

print("Додавання елементів до списку")
L.append(9)
print(L)
L2 = [100, 200,300]
L.extend(L2)
print(L)
L.insert(0, -1)
print(L)

print("Видалення елементів зі списку")
L.remove(1)
print(L)
L.pop(0)
print(L)
L.pop() # видаляє останній елемент
print(L)
del L[1:4] # видаляє елементи з індексами від 1 до 3
print(L)

print("Сортування списку")
L.sort()
print(L)
sorted_list = sorted(L)
L.reverse()
print(L)

print("Довжина списку")
print(len(L))

print("Слайсинг списку")
print(L[1:4]) # елементи з індексами від 1 до 3
print(L[:3]) # перші 3 елементи
print(L[3:]) # елементи з індексом 3 і далі
print(L[-3:]) # останні 3 елементи
print(L[::2]) # кожен другий елемент

print("Перетворення списків")
my_tuple = (1, 2, 3, 3)
my_list = list(my_tuple)
print(my_list)
my_set = {1, 2, 3, 3}
my_list_from_set = list(my_set)
print(my_list_from_set)

