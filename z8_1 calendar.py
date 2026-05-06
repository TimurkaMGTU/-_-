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
    # Берём первые 1000 пар (даже если union не произойдёт)
    for idx in range(1000):
        dist2, i, j = pairs[idx]
        dsu.union(i, j)  # union, даже если уже вместе

    # Считаем размеры компонент
    comp_sizes = {}
    for i in range(n):
        root = dsu.find(i)
        comp_sizes[root] = comp_sizes.get(root, 0) + 1

    sizes = sorted(comp_sizes.values(), reverse=True)
    print(f"Количество компонент: {len(sizes)}")
    print(f"Размеры трёх самых больших: {sizes[:3]}")

    result = sizes[0] * sizes[1] * sizes[2]
    print(f"Произведение размеров трёх самых больших компонент: {result}")


if __name__ == "__main__":
    main()