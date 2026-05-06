def count_zero_during_rotation(instructions):
    pos = 50
    count = 0
    for line in instructions.strip().splitlines():
        direction = line[0]
        steps = int(line[1:])
        delta = -1 if direction == 'L' else 1
        for _ in range(steps):
            pos = (pos + delta) % 100
            if pos == 0:
                count += 1
    return count

# Чтение данных из файла z1.txt
with open("C:/Users/ASUS/OneDrive/Рабочий стол/z1.txt", 'r') as f:
    data = f.read()

result = count_zero_during_rotation(data)
print(f"Пароль (сколько раз диск показывает 0 во время вращения): {result}")