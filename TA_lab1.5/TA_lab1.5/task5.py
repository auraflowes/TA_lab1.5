dict_digital = {
    "Laptop": 12, 
    "Phone": 3, 
    "Tablet": 4,
    "Monitor": 10,
    "Mouse": 2
}

stock_list = list(dict_digital.items())
print("Список товарів (кортежі):", stock_list)

print("\nТовари, яких менше 5 одиниць:")
for product, count in stock_list:
    if count < 5:
        print(f" - {product}: {count} шт.")

print(f"\nВсього категорій: {len(dict_digital)}")
