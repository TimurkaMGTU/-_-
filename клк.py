import heapq
import os
import tempfile

# ========== ПЕРЕМЕННЫЕ ДЛЯ ФАЙЛОВ ==========
INPUT_FILE = "C:/Users/ASUS/Downloads/1_27_B.txt"  # исходный файл (должен существовать)
OUTPUT_FILE = "output.txt"  # результат (создастся сам)
CHUNK_SIZE = 100000  # размер чанка
CHUNKS_FOLDER = "chunks"  # папка для чанков (будет создана)
KEEP_CHUNKS = False  # True - не удалять чанки, False - удалить


# ========== СОРТИРОВКА ==========
def external_sort(input_file, output_file, chunk_size, chunks_folder, keep_chunks):
    # Создаем папку для чанков
    if not os.path.exists(chunks_folder):
        os.makedirs(chunks_folder)

    temp_files = []

    print("Шаг 1: Разбиение на чанки...")
    with open(input_file, 'r') as f:
        chunk = []
        chunk_num = 0

        for line in f:
            chunk.append(int(line))
            if len(chunk) >= chunk_size:
                chunk.sort()

                # Сохраняем чанк в отдельный файл
                chunk_file = os.path.join(chunks_folder, f"chunk_{chunk_num}.txt")
                with open(chunk_file, 'w') as cf:
                    cf.write('\n'.join(map(str, chunk)) + '\n')

                temp_files.append(chunk_file)
                print(f"  Создан чанк {chunk_num}: {chunk_file} ({len(chunk)} чисел)")

                chunk = []
                chunk_num += 1

        # Последний чанк
        if chunk:
            chunk.sort()
            chunk_file = os.path.join(chunks_folder, f"chunk_{chunk_num}.txt")
            with open(chunk_file, 'w') as cf:
                cf.write('\n'.join(map(str, chunk)) + '\n')
            temp_files.append(chunk_file)
            print(f"  Создан чанк {chunk_num}: {chunk_file} ({len(chunk)} чисел)")

    print(f"\nСоздано {len(temp_files)} чанков")

    print("\nШаг 2: Слияние чанков...")
    with open(output_file, 'w') as out:
        files = [open(f) for f in temp_files]

        def gen(f):
            for line in f:
                yield int(line)

        # Сливаем все чанки
        merged = heapq.merge(*[gen(f) for f in files])

        count = 0
        for num in merged:
            out.write(f"{num}\n")
            count += 1
            if count % 1000000 == 0:
                print(f"  Записано {count:,} чисел...")

        for f in files:
            f.close()

    print(f"\nЗаписано {count:,} чисел в {output_file}")

    # Удаляем чанки если нужно
    if not keep_chunks:
        print("\nШаг 3: Удаление временных чанков...")
        for f in temp_files:
            os.unlink(f)
        os.rmdir(chunks_folder)
        print("Чанки удалены")
    else:
        print(f"\nЧанки сохранены в папке: {chunks_folder}")


# ========== СОЗДАЕМ ТЕСТОВЫЙ ФАЙЛ ==========
def create_test_file():
    """Создает тестовый файл с числами от 100 до 1"""
    print(f"Создаю тестовый файл {INPUT_FILE}...")
    with open(INPUT_FILE, 'w') as f:
        for i in range(100, 0, -1):
            f.write(f"{i}\n")
    print(f"Создано {100} чисел (от 100 до 1)")


# ========== ЗАПУСК ==========
if __name__ == "__main__":
    # Создаем тестовый файл (если нужно)
    if not os.path.exists(INPUT_FILE):
        create_test_file()
    else:
        print(f"Файл {INPUT_FILE} уже существует")

    print("\n" + "=" * 50)
    print("ЗАПУСК СОРТИРОВКИ")
    print("=" * 50)

    # Сортируем
    external_sort(INPUT_FILE, OUTPUT_FILE, CHUNK_SIZE, CHUNKS_FOLDER, KEEP_CHUNKS)

    print("\n" + "=" * 50)
    print("ПРОВЕРКА РЕЗУЛЬТАТА")
    print("=" * 50)

    # Проверяем результат
    with open(OUTPUT_FILE, 'r') as f:
        numbers = [int(line) for line in f]
        print(f"Всего чисел: {len(numbers)}")
        print(f"Первые 10: {numbers[:10]}")
        print(f"Последние 10: {numbers[-10:]}")

        # Проверяем сортировку
        if numbers == sorted(numbers):
            print("✓ Файл отсортирован правильно!")
        else:
            print("✗ Ошибка: файл не отсортирован!")