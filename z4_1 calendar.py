def count_accessible(grid):
    rows = len(grid)
    cols = len(grid[0])
    accessible = 0

    # Смещения для 8 соседей
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1), (0, 1),
                  (1, -1), (1, 0), (1, 1)]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                count_neighbors = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '@':
                        count_neighbors += 1
                        if count_neighbors >= 4:
                            break
                if count_neighbors < 4:
                    accessible += 1
    return accessible


# Чтение файла
with open("C:/Users/ASUS/OneDrive/Рабочий стол/z4.txt", 'r') as f:
    grid = [list(line.strip()) for line in f.readlines()]

result = count_accessible(grid)
print(f"Количество рулонов бумаги, к которым можно подъехать: {result}")