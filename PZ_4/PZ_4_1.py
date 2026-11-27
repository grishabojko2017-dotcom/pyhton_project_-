# Ввод цены 1 кг конфет
price = float(input("Введите цену 1 кг конфет (руб.): "))

# Вывод стоимости для 0.1, 0.2, ..., 1 кг
print("\nВес (кг)\tСтоимость (руб.)")
print("-" * 30)

for i in range(1, 11):
    weight = i / 10          # 0.1, 0.2, ..., 1.0
    cost = price * weight
    print(f"{weight:.1f}\t\t{cost:.2f}")