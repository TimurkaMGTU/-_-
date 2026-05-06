import re


def solve_worksheet(filename):
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f]

    num_lines = lines[:4]
    ops_line = lines[4]

    # Разбиваем каждую строку по одному пробелу
    split_num_lines = [re.split(r'(\s+)', line) for line in num_lines]
    # Но лучше просто line.split(' ') с сохранением пустых строк?
    # Воспользуемся простым split с maxsplit, но это сложно.

    # Самый простой способ: заменить два и более пробела на специальный разделитель |, затем split
    # Но давайте сделаем надёжно: найдём все числа в строке с их позициями.
    # Или: разбиваем по пробелам, группируем по задачам на основе пустых строк.

    # Разбиваем каждую строку по одному пробелу
    tokens_lines = [line.split(' ') for line in num_lines]
    ops_tokens = ops_line.split(' ')

    # Теперь группируем: идём по токенам первой строки, собираем задачу
    tasks = []
    current_task_nums = [[] for _ in range(4)]  # 4 строки чисел
    i = 0
    while i < len(tokens_lines[0]):
        # Если токен пустой — конец задачи
        all_empty = all(tokens_lines[row][i] == '' for row in range(4))
        if all_empty and any(len(current_task_nums[row]) > 0 for row in range(4)):
            # Сохраняем задачу
            tasks.append([list(filter(None, current_task_nums[row])) for row in range(4)])
            current_task_nums = [[] for _ in range(4)]
            i += 1
            continue

        # Добавляем токены в текущую задачу
        for row in range(4):
            if i < len(tokens_lines[row]):
                token = tokens_lines[row][i]
                if token != '':
                    current_task_nums[row].append(token)
        i += 1

    # Последняя задача
    if any(len(current_task_nums[row]) > 0 for row in range(4)):
        tasks.append([list(filter(None, current_task_nums[row])) for row in range(4)])

    # Теперь операции: убираем пустые строки
    ops = [op for op in ops_tokens if op != '']

    # Проверяем количество задач и операций
    if len(tasks) != len(ops):
        raise ValueError(f"Количество задач {len(tasks)} не совпадает с количеством операций {len(ops)}")

    total_sum = 0
    for task_idx in range(len(tasks)):
        nums = []
        for row in range(4):
            nums.extend([int(x) for x in tasks[task_idx][row]])
        op = ops[task_idx]
        if op == '+':
            result = sum(nums)
        elif op == '*':
            result = 1
            for n in nums:
                result *= n
        else:
            raise ValueError(f"Неизвестная операция {op}")
        total_sum += result

    return total_sum


result = solve_worksheet("C:/Users/ASUS/OneDrive/Рабочий стол/z6.txt")
print(f"Сумма всех результатов: {result}")