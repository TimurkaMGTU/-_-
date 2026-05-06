def max_k_digit_number(s, k=12):
    n = len(s)
    if k > n:
        return None
    result = []
    last_pos = -1
    for i in range(k):
        # доступные позиции: от last_pos+1 до n - (k - i)
        start = last_pos + 1
        end = n - (k - i)
        # ищем максимальную цифру в этом диапазоне
        max_digit = '0'
        max_pos = start
        for pos in range(start, end + 1):
            if s[pos] > max_digit:
                max_digit = s[pos]
                max_pos = pos
        result.append(max_digit)
        last_pos = max_pos
    return int(''.join(result))


def solve():
    with open("C:/Users/ASUS/OneDrive/Рабочий стол/z3.txt", 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    total = 0
    for line in lines:
        total += max_k_digit_number(line, 12)

    return total


result = solve()
print(f"Общее выходное напряжение (12 цифр): {result}")