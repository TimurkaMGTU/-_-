import pandas as pd
import string
import random

# Загрузка прайс-листа из CSV
price_list = pd.read_csv("C:/Users/ASUS/Downloads/Telegram Desktop/products.csv", index_col='product')['price']

print("Прайс-лист:")
print(price_list.head(10))


# Задание 1: Функция cheque используя только pandas
def cheque(price_list, products_series, quantities_series):
    """
    Создает DataFrame чека на основе Series товаров и количеств
    """
    # Создаем временный DataFrame из двух Series
    temp_df = pd.DataFrame({
        'product': products_series,
        'number': quantities_series
    })

    # Добавляем цену из прайс-листа
    temp_df['price'] = temp_df['product'].map(price_list)

    # Вычисляем стоимость и явно указываем тип float
    temp_df['cost'] = (temp_df['price'] * temp_df['number']).astype(float)

    # Сортируем по названию продукта
    result_df = temp_df.sort_values('product').reset_index(drop=True)

    return result_df[['product', 'price', 'number', 'cost']]


# Задание 2: Функция discount - ОБНОВЛЕННАЯ ЛОГИКА
def discount(cheque_df):
    """
    Применяет скидку:
    - 50% для товаров с количеством > 2
    - 25% для товаров с количеством <= 2
    """
    df = cheque_df.copy()

    # Сначала преобразуем всю колонку cost в float
    df['cost'] = df['cost'].astype(float)

    # Создаем маски для разных условий скидки
    mask_more_than_2 = df['number'] > 2  # Скидка 50%
    mask_less_equal_2 = df['number'] <= 2  # Скидка 25%

    # Применяем скидки
    df.loc[mask_more_than_2, 'cost'] = df.loc[mask_more_than_2, 'cost'] * 0.5  # 50% скидка
    df.loc[mask_less_equal_2, 'cost'] = df.loc[mask_less_equal_2, 'cost'] * 0.75  # 25% скидка (100% - 25% = 75%)

    return df


# Альтернативный вариант с использованием np.where
def discount_v2(cheque_df):
    """
    Альтернативная версия с использованием np.where
    """
    import numpy as np
    df = cheque_df.copy()
    df['cost'] = df['cost'].astype(float)

    # np.where(условие, значение_если_True, значение_если_False)
    df['cost'] = np.where(
        df['number'] > 2,
        df['cost'] * 0.5,  # Скидка 50% если количество > 2
        df['cost'] * 0.75  # Скидка 25% если количество <= 2
    )

    return df


# Задание 3: Функция length_stats
def length_stats(cheque_df):
    """
    Возвращает Series с длинами названий товаров
    """
    # Векторные операции для очистки текста
    cleaned_words = (cheque_df['product']
                     .str.lower()
                     .str.replace(f'[{string.punctuation}{string.digits}]', '', regex=True))

    # Получаем уникальные слова и сортируем
    unique_words = cleaned_words.drop_duplicates().sort_values()

    # Вычисляем длины
    lengths = unique_words.str.len()

    return lengths


# Задание 4: Функция get_long
def get_long(cheque_df, min_length=5):
    """
    Фильтрует чек по минимальной длине названия продукта
    """
    mask = cheque_df['product'].str.len() >= min_length
    return cheque_df[mask].copy()


# Создаем данные для покупок используя pandas
def create_random_purchases(price_list, num_items=15):
    """
    Создает случайные покупки используя только pandas
    """
    # Выбираем случайные товары из прайс-листа
    random_products = (price_list
                       .sample(n=num_items, random_state=42)
                       .index)

    # Создаем случайные количества (от 1 до 5)
    random_quantities = pd.Series([random.randint(1, 5) for _ in range(num_items)])

    return random_products, random_quantities


# Демонстрация работы
print("\n" + "=" * 60)
print("ДЕМОНСТРАЦИЯ РАБОТЫ ФУНКЦИЙ С НОВОЙ ЛОГИКОЙ СКИДОК")
print("=" * 60)

# Создаем покупки
products_series, quantities_series = create_random_purchases(price_list, 12)

print("\n1. СЛУЧАЙНЫЕ ПОКУПКИ:")
purchase_info = pd.DataFrame({
    'product': products_series,
    'quantity': quantities_series
})
print(purchase_info)

# Создаем чек
print("\n2. СОЗДАНИЕ ЧЕКА:")
cheque_df = cheque(price_list, products_series, quantities_series)
print(cheque_df)

# Применяем скидку
print("\n3. ЧЕК СО СКИДКАМИ:")
print("   - Скидка 50% для товаров с количеством > 2")
print("   - Скидка 25% для товаров с количеством <= 2")
discounted_df = discount(cheque_df)
print(discounted_df)

# Показываем разницу
print("\n4. СРАВНЕНИЕ СТОИМОСТЕЙ:")
original_total = cheque_df['cost'].sum()
discounted_total = discounted_df['cost'].sum()

print(f"Общая стоимость до скидки: {original_total:.2f} руб.")
print(f"Общая стоимость после скидки: {discounted_total:.2f} руб.")
print(f"Экономия: {original_total - discounted_total:.2f} руб.")
print(f"Итоговая скидка: {(1 - discounted_total / original_total) * 100:.1f}%")

# Детальный анализ скидок
print("\n5. ДЕТАЛЬНЫЙ АНАЛИЗ СКИДОК:")
print("-" * 40)


# Группируем по количеству и типу скидки
def analyze_discounts(original_df, discounted_df):
    analysis_df = original_df.copy()
    analysis_df['cost_after_discount'] = discounted_df['cost']
    analysis_df['discount_amount'] = analysis_df['cost'] - analysis_df['cost_after_discount']
    analysis_df['discount_percent'] = (analysis_df['discount_amount'] / analysis_df['cost']) * 100
    analysis_df['discount_type'] = analysis_df['number'].apply(
        lambda x: '50%' if x > 2 else '25%'
    )
    return analysis_df


discount_analysis = analyze_discounts(cheque_df, discounted_df)
print(discount_analysis[['product', 'number', 'cost', 'cost_after_discount', 'discount_type', 'discount_amount']])

# Статистика по скидкам
print("\n6. СТАТИСТИКА ПО СКИДКАМ:")
discount_stats = discount_analysis.groupby('discount_type').agg({
    'product': 'count',
    'cost': 'sum',
    'cost_after_discount': 'sum',
    'discount_amount': 'sum'
}).rename(columns={'product': 'количество_товаров'})

print(discount_stats)

# Статистика длин
print("\n7. СТАТИСТИКА ДЛИН НАЗВАНИЙ:")
lengths_series = length_stats(cheque_df)
print(lengths_series)

# Пример с конкретными товарами для демонстрации логики
print("\n" + "=" * 60)
print("ПРИМЕР С КОНКРЕТНЫМИ ТОВАРАМИ ДЛЯ ДЕМОНСТРАЦИИ ЛОГИКИ")
print("=" * 60)

# Создаем Series с конкретными товарами и количествами
specific_products = pd.Series(['bread', 'milk', 'cheese', 'chocolate', 'apple', 'butter'])
specific_quantities = pd.Series([1, 2, 3, 4, 1, 2])  # Разные количества для демонстрации

specific_cheque = cheque(price_list, specific_products, specific_quantities)
print("Чек с конкретными товарами:")
print(specific_cheque)

specific_discounted = discount(specific_cheque)
print("\nЧек со скидками:")
print(specific_discounted)

# Показываем логику скидок
print("\nЛОГИКА ПРИМЕНЕНИЯ СКИДОК:")
for i, row in specific_cheque.iterrows():
    product = row['product']
    number = row['number']
    original_cost = row['cost']
    discounted_cost = specific_discounted.loc[i, 'cost']
    discount_type = '50%' if number > 2 else '25%'

    print(f"{product:10} | Количество: {number} | "
          f"Исходная стоимость: {original_cost:6.1f} | "
          f"Скидка: {discount_type} | "
          f"Итоговая стоимость: {discounted_cost:6.1f}")

# Сохраняем результаты
print("\n" + "=" * 60)
print("СОХРАНЕНИЕ РЕЗУЛЬТАТОВ")
print("=" * 60)

cheque_df.to_csv("original_cheque.csv", index=False)
discounted_df.to_csv("discounted_cheque_new_logic.csv", index=False)
discount_analysis.to_csv("discount_analysis.csv", index=False)

print("Файлы сохранены:")
print("- original_cheque.csv")
print("- discounted_cheque_new_logic.csv")
print("- discount_analysis.csv")