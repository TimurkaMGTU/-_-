def max_two_digit_number(s):
    n = len(s)
    max_first = -1
    max_second = -1

    # Ищем максимальную первую цифру (не на последней позиции)
    for i in range(n - 1):
        d = int(s[i])
        if d > max_first:
            max_first = d

    # Теперь для всех позиций с max_first ищем максимальную вторую цифру правее
    for i in range(n - 1):
        if int(s[i]) == max_first:
            # Ищем максимальную цифру справа от i
            for j in range(i + 1, n):
                d2 = int(s[j])
                if d2 > max_second:
                    max_second = d2

    return max_first * 10 + max_second


def solve():
    # Чтение данных из файла z3.txt
    with open("C:/Users/ASUS/OneDrive/Рабочий стол/z3.txt", 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    total = 0
    for line in lines:
        total += max_two_digit_number(line)

    return total


result = solve()
print(f"Общее выходное напряжение: {result}")