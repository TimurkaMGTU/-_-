def simulate_removal(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Преобразуем в список списков для изменений
    current_grid = [list(row) for row in grid]

    total_removed = 0

    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1), (0, 1),
                  (1, -1), (1, 0), (1, 1)]

    while True:
        to_remove = []

        # Находим рулоны для удаления на этом шаге
        for r in range(rows):
            for c in range(cols):
                if current_grid[r][c] == '@':
                    count_neighbors = 0
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and current_grid[nr][nc] == '@':
                            count_neighbors += 1
                            if count_neighbors >= 4:
                                break
                    if count_neighbors < 4:
                        to_remove.append((r, c))

        if not to_remove:
            break

        # Удаляем их
        for r, c in to_remove:
            current_grid[r][c] = '.'

        total_removed += len(to_remove)

    return total_removed


# Чтение файла
with open("C:/Users/ASUS/OneDrive/Рабочий стол/z4.txt", 'r') as f:
    grid = [line.strip() for line in f.readlines()]

result = simulate_removal(grid)
print(f"Всего рулонов, которые можно убрать: {result}")