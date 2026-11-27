# Ввод первого члена и знаменателя геометрической прогрессии
A = float(input("Введите первый член прогрессии A: "))
D = float(input("Введите знаменатель прогрессии D: "))

# Формируем список из 10 первых членов прогрессии
progression = []          # пустой список
current = A               # текущий член прогрессии

for i in range(10):
    progression.append(current)   # добавляем текущий член в список
    current = current * D         # вычисляем следующий член

# Вывод результата
print("\nПервые 10 членов геометрической прогрессии:")
print(progression)

# Красивый вывод по одному элементу
print("\nПо элементам:")
for i, value in enumerate(progression, start=1):
    print(f"a{i} = {value}")