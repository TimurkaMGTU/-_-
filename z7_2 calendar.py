from collections import defaultdict


def read_input(filename):
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f]
    return lines


def find_start(lines):
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == 'S':
                return r, c
    return 0, 0


def count_timelines(lines):
    rows = len(lines)
    cols = len(lines[0])

    start_r, start_c = find_start(lines)

    # dp: словарь (r, c) -> количество временных линий в этой позиции в чётной строке
    dp = defaultdict(int)
    dp[(start_r, start_c)] = 1

    total_timelines = 0  # линии, которые уже завершились (вышли за границы)

    # Идём только по чётным строкам: 0, 2, 4, ...
    for r in range(0, rows, 2):
        new_dp = defaultdict(int)

        for (pos_r, pos_c), count in dp.items():
            if pos_r != r:
                # Эта позиция уже обработана на предыдущих итерациях
                continue

            ch = lines[pos_r][pos_c]

            if ch == '^':
                # Расщепление: каждая из count линий порождает две новых
                # Левая ветвь: (r+1, c-1) -> затем вниз в (r+2, c-1)
                # Но из нечётной строки переход только вниз, значит конечная позиция: (r+2, c-1)
                # Проверяем границы:

                # Левая новая позиция
                if pos_r + 2 < rows and pos_c - 2 >= 0:
                    new_dp[(pos_r + 2, pos_c - 2)] += count
                else:
                    # Линия вышла за границы - завершается, но была создана
                    total_timelines += count

                # Правая новая позиция
                if pos_r + 2 < rows and pos_c + 2 < cols:
                    new_dp[(pos_r + 2, pos_c + 2)] += count
                else:
                    total_timelines += count

            else:  # '.' или 'S' - движение прямо вниз
                if pos_r + 2 < rows:
                    new_dp[(pos_r + 2, pos_c)] += count
                else:
                    total_timelines += count

        dp = new_dp

    # Добавляем линии, которые остались активны в конце (в последней строке)
    # Но они ещё не завершились, но по условию частица завершит все возможные пути
    # Значит, после последней строки они уйдут за границы
    # Каждая такая линия даёт +1 к итоговому счётчику
    for count in dp.values():
        total_timelines += count

    return total_timelines


def main():
    lines = read_input("C:/Users/ASUS/OneDrive/Рабочий стол/z7.txt")
    result = count_timelines(lines)
    print(f"Количество временных линий: {result}")


if __name__ == "__main__":
    main()