#Множина
s = {1, 2, 3, 4, 5}
print(s)

print("Додавання/видалення елементів до множини")
s.add(60)
print(s)
s.remove(2)
print(s)
s.discard(60) 
print(s)

print("Операції з множинами")
s2 = {4, 5, 6, 7}
print("Об'єднання множин через методи")
print("Об'єднання множин", s.union(s2))
print("Перетин множин", s.intersection(s2))
print("Різниця множин", s.difference(s2))
print("Симетрична різниця множин", s.symmetric_difference(s2))  

print("Об'єднання множин через оператори")
print("Об'єднання множин", s | s2)
print("Перетин множин", s & s2)
print("Різниця множин", s - s2)
print("Симетрична різниця множин", s ^ s2)

print("Порівняння множин")
print(s < s2)   # s є власною підмножиною s2?
print(s > s2)   # s є надмножиною s2?
print(s <= s2)  # s є підмножиною або рівною s2?
print(s >= s2)  # s є надмножиною або рівною s2?

print("Перетворення множин")
print("Перетворення множини в список")
list_from_set = list(s)
print(list_from_set)
print("Перетворення списку в множину")
my_list = [1, 2, 3, 4, 5]
set_from_list = set(my_list)
print(set_from_list)


