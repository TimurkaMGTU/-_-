from collections import defaultdict


def read_input(filename):
    """Чтение схемы из файла"""
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f]
    return lines


def find_start(lines):
    """Поиск начальной позиции S"""
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == 'S':
                return r, c
    return 0, 0


def simulate_tachyon_beam_correct(lines):
    """Симуляция распространения тахионного луча с учётом объединения лучей"""
    rows = len(lines)
    cols = len(lines[0])

    # Находим начальную позицию
    start_r, start_c = find_start(lines)

    # beams - множество позиций с активными лучами
    # Мы храним только позиции, не количество лучей, так как они объединяются
    beams = set([(start_r, start_c)])

    # Счётчик разветвлений
    split_count = 0

    # Проходим по всем строкам сверху вниз
    for r in range(rows):
        # Если на текущей строке нет лучей, переходим к следующей
        if not beams:
            continue

        # Множество для хранения позиций с '^', которые будут активированы на этом шаге
        splitters_to_activate = set()

        # Множество для новых лучей
        new_beams_set = set()

        # Сначала находим все расщепители, которые будут активированы
        for (beam_r, beam_c) in beams:
            if beam_r != r:
                continue

            if lines[beam_r][beam_c] == '^':
                splitters_to_activate.add((beam_r, beam_c))

        # Учитываем каждое сработавшее разветвление только один раз
        split_count += len(splitters_to_activate)

        # Теперь создаём новые лучи от всех активных позиций
        for (beam_r, beam_c) in beams:
            if beam_r != r:
                continue

            ch = lines[beam_r][beam_c]

            if ch == '^':
                # Создаём два новых луча
                if beam_r + 1 < rows and beam_c - 1 >= 0:
                    new_beams_set.add((beam_r + 1, beam_c - 1))

                if beam_r + 1 < rows and beam_c + 1 < cols:
                    new_beams_set.add((beam_r + 1, beam_c + 1))

            else:  # '.' или 'S'
                if beam_r + 1 < rows:
                    new_beams_set.add((beam_r + 1, beam_c))

        # Обновляем beams для следующей итерации
        beams = new_beams_set

    return split_count


def main():
    # Читаем входные данные
    lines = read_input("C:/Users/ASUS/OneDrive/Рабочий стол/z7.txt")

    # Симулируем распространение луча
    result = simulate_tachyon_beam_correct(lines)

    print(f"Количество разветвлений луча: {result}")


if __name__ == "__main__":
    main()