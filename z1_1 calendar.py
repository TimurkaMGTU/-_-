def count_zero_occurrences(instructions):
    pos = 50
    count = 0
    for line in instructions.strip().splitlines():
        direction = line[0]
        steps = int(line[1:])
        if direction == 'L':
            pos = (pos - steps) % 100
        else:  # 'R'
            pos = (pos + steps) % 100
        if pos == 0:
            count += 1
    return count

# Чтение данных из файла z1.txt
with open("C:/Users/ASUS/OneDrive/Рабочий стол/z1.txt", 'r') as f:
    data = f.read()

result = count_zero_occurrences(data)
print(f"Пароль (сколько раз диск показывает 0): {result}")