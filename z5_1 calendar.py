def count_fresh_ingredients(filename):
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    intervals = []
    ids = []

    # Определяем границу между интервалами и ID
    # Сначала все строки, содержащие '-', это интервалы
    # После них идут одиночные числа
    i = 0
    while i < len(lines) and '-' in lines[i]:
        start, end = map(int, lines[i].split('-'))
        intervals.append((start, end))
        i += 1

    # Оставшиеся строки — ID
    while i < len(lines):
        if lines[i]:  # пропустим пустые строки, если есть
            ids.append(int(lines[i]))
        i += 1

    # Считаем свежие
    fresh_count = 0
    for ingredient_id in ids:
        fresh = any(start <= ingredient_id <= end for start, end in intervals)
        if fresh:
            fresh_count += 1

    return fresh_count


result = count_fresh_ingredients("C:/Users/ASUS/OneDrive/Рабочий стол/z5.txt")
print(f"Количество свежих ингредиентов: {result}")