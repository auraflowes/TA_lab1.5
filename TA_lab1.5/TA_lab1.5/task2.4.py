#Словники
d = {'a': 1, 'b': 2, 'c': 3}
print(d)

print("Методи словників")
a = d.get('a') # отримуємо значення за ключем 'a'
print(a)

view = d.items() # отримуємо всі пари ключ-значення словника у вигляді об'єкта dict_items
print(view)

key = d.keys() # отримуємо всі ключі словника
print(key)

value = d.values() # отримуємо всі значення словника
print(value)

remove = d.pop('b') # видаляємо пару ключ-значення за ключем 'b' та повертаємо його значення
print(remove)

d2 = {'d': 4, 'e': 5}
d.update(d2) # додаємо всі пари ключ-значення з d2 до d
print(d)

print("Перетворення словників")
print("Перетворення ключів словника в список")
list_k = list(d.keys())
print(list_k)
print("Перетворення значень словника в список")
list_v = list(d.values())
print(list_v)
