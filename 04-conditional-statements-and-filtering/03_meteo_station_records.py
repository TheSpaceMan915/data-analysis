"""
Метеостанция за неделю записала дневную температуру воздуха:
18, 21, 17, 24, 22, 19, 25 градусов.

Дежурный должен найти самый холодный и самый тёплый день,
но сначала проверить себя: посчитать минимум и максимум вручную,
проходя список циклом,
а затем сверить свои значения со встроенными функциями min() и max().

Программа должна сообщить найденные вручную минимум и максимум и подтвердить,
совпадают ли они со встроенными функциями.
"""

temperatures = [18, 21, 17, 24, 22, 19, 25]

min_temperature = temperatures[0]
max_temperature = temperatures[0]

for i in range(1, len(temperatures)):
    if temperatures[i] > max_temperature:
        max_temperature = temperatures[i]
    if temperatures[i] < min_temperature:
        min_temperature = temperatures[i]

print(f"Минимальная температура: {min_temperature}")
print(f"Максимальная температура: {max_temperature}")

if min_temperature == min(temperatures):
    print("Минимальные значения совпадают")
else:
    print("Минимальные значения не совпадают")

if max_temperature == max(temperatures):
    print("Максимальные значения совпадают")
else:
    print("Максимальные значения не совпадают")