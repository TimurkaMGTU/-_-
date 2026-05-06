import math


def read_boxes(filename):
    boxes = []
    with open(filename, 'r') as f:
        for line in f:
            x, y, z = map(int, line.strip().split(','))
            boxes.append((x, y, z))
    return boxes


def squared_dist(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True


def main():
    boxes = read_boxes("C:/Users/ASUS/OneDrive/Рабочий стол/z8.txt")
    n = len(boxes)
    print(f"Всего коробок: {n}")

    # Генерируем все пары (i, j) с i < j
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            dist2 = squared_dist(boxes[i], boxes[j])
            pairs.append((dist2, i, j))

    print(f"Всего пар: {len(pairs)}")
    # Сортируем по расстоянию
    pairs.sort(key=lambda x: x[0])

    dsu = DSU(n)
    last_pair = None

    for dist2, i, j in pairs:
        if dsu.union(i, j):
            last_pair = (i, j)
            if dsu.components == 1:
                break

    if last_pair is None:
        print("Все коробки уже в одной компоненте с самого начала?")
        return

    x1 = boxes[last_pair[0]][0]
    x2 = boxes[last_pair[1]][0]
    result = x1 * x2
    print(f"Последнее соединение: коробки {last_pair[0]} и {last_pair[1]}")
    print(f"Координаты X: {x1} и {x2}")
    print(f"Произведение X координат: {result}")


if __name__ == "__main__":
    main()