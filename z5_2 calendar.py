def total_fresh_ids(filename):
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    intervals = []
    for line in lines:
        if '-' in line:
            start, end = map(int, line.split('-'))
            intervals.append((start, end))
        else:
            # Если встретили не-интервал, останавливаемся
            # (в этом задании нам нужны только интервалы до пустой строки,
            # но в файле нет пустой строки, поэтому берём все строки с '-')
            pass

    # Сортируем интервалы по началу
    intervals.sort(key=lambda x: x[0])

    # Объединяем интервалы
    merged = []
    for start, end in intervals:
        if not merged:
            merged.append([start, end])
        else:
            last_start, last_end = merged[-1]
            if start <= last_end + 1:  # перекрываются или касаются
                merged[-1][1] = max(last_end, end)
            else:
                merged.append([start, end])

    # Считаем общее количество чисел
    total = 0
    for start, end in merged:
        total += (end - start + 1)

    return total


result = total_fresh_ids("C:/Users/ASUS/OneDrive/Рабочий стол/z5.txt")
print(f"Общее количество свежих ID в диапазонах: {result}")