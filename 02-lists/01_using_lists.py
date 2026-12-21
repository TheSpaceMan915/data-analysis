# Создать список
grades = [4, 2, 3, 5]
names = list()

# Обратиться к элементу списка
first_number = grades[0]
last_number = grades[-1]
print(f"Первый элемент: {first_number}")
print(f"Последний элемент: {last_number}")

# Использовать срезы
print(f"С начальным индексом: {grades[0:3]}")
print(f"Без начального индекса: {grades[:2]}")
print(f"До последнего элемента: {grades[:-1]}")

nums = [10, 20, 30, 40]
print(f"С предпоследнего элемента: {nums[-2:]}")

# Изменить список
new_grades = [4, 2, 3, 5]

new_grades.append(2)
print(f"Список с новым элементом: {new_grades}")

new_grades[0] = 1
print(f"Новые оценки: {new_grades}")

current_month_grades = [2, 2]
new_grades.extend(current_month_grades)
print(f"Расширенный список оценок: {new_grades}")

# Отсортировать список
samples = [55, 11, 12, 53, 14]
samples.sort()
new_samples = sorted(samples, reverse=True)
print(f"Отсортированный список: {new_samples}")