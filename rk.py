import random
import string
from collections import Counter
import time


def find_anagrams(s, p):
    """Поиск анаграмм: возвращает список индексов"""
    if len(p) > len(s):
        return []

    # Считаем буквы в шаблоне
    pattern_count = Counter(p)

    # Первое окно (первые len(p) символов)
    window = Counter(s[:len(p)])

    # Проверяем первое окно
    result = [0] if window == pattern_count else []

    # Сдвигаем окно по всей строке
    for i in range(len(p), len(s)):
        # Убираем левый символ
        left_char = s[i - len(p)]
        window[left_char] -= 1
        if window[left_char] == 0:
            del window[left_char]

        # Добавляем правый символ
        right_char = s[i]
        window[right_char] += 1

        # Проверяем, анаграмма ли текущее окно
        if window == pattern_count:
            result.append(i - len(p) + 1)

    return result


# ========== ГЕНЕРАЦИЯ ДАННЫХ ==========
print("=" * 60)
print("ПОИСК АНАГРАММ В СЛУЧАЙНОЙ СТРОКЕ")
print("=" * 60)

# Параметры
n = 10 ** 5  # 100,000 символов

print(f"\n1. СОЗДАЕМ СЛУЧАЙНУЮ СТРОКУ из {n:,} букв...")
s = ''.join(random.choice(string.ascii_lowercase) for _ in range(n))
print(f"   Первые 50 символов: {s[:50]}...")

print(f"\n2. СОЗДАЕМ СЛУЧАЙНЫЙ ШАБЛОН (длина 3-10 букв)...")
p = ''.join(random.choice(string.ascii_lowercase) for _ in range(random.randint(3, 10)))
print(f"   Шаблон: '{p}'")

# ========== ПОИСК АНАГРАММ ==========
print(f"\n3. ИЩЕМ АНАГРАММЫ '{p}' в строке...")
print(f"   (Проверяем каждое окно из {len(p)} букв)")

start = time.time()
result = find_anagrams(s, p)
elapsed = time.time() - start

# ========== РЕЗУЛЬТАТЫ ==========
print(f"\n4. РЕЗУЛЬТАТЫ ПОИСКА:")
print(f"   Найдено анаграмм: {len(result)}")
print(f"   Время поиска: {elapsed:.4f} секунд")
print(f"   Скорость: {n / elapsed:.0f} символов/сек")

if result:
    print(f"\n   Индексы первых 10 анаграмм: {result[:10]}")
    if len(result) > 10:
        print(f"   ... и еще {len(result) - 10} анаграмм")

    # Показываем пример первой найденной анаграммы
    first_idx = result[0]
    print(f"\n   ПРИМЕР АНАГРАММЫ:")
    print(f"   Индекс {first_idx}: '{s[first_idx:first_idx + len(p)]}'")

    # Показываем контекст
    start_idx = max(0, first_idx - 10)
    end_idx = min(len(s), first_idx + len(p) + 10)
    print(f"   ...{s[start_idx:first_idx]}[{s[first_idx:first_idx + len(p)]}]{s[first_idx + len(p):end_idx]}...")
else:
    print(f"\n   Анаграммы '{p}' не найдены в строке")

# ========== ДЕМОНСТРАЦИЯ НА МАЛЕНЬКОМ ПРИМЕРЕ ==========
print("\n" + "=" * 60)
print("ДЛЯ НАГЛЯДНОСТИ: пример с маленькой строкой")
print("=" * 60)

demo_s = "cbaebabacd"
demo_p = "abc"
demo_result = find_anagrams(demo_s, demo_p)

print(f"\nСтрока: {demo_s}")
print(f"Шаблон: {demo_p}")
print(f"Анаграммы найдены на индексах: {demo_result}")
print(f"\nПояснение:")
print(f"  Индекс 0: '{demo_s[0:3]}' → это анаграмма '{demo_p}'")
print(f"  Индекс 6: '{demo_s[6:9]}' → это тоже анаграмма '{demo_p}'")