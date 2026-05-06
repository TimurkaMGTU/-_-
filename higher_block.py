import json
import os

# Загрузка заданий из JSON файла
def load_tasks():
    json_path = os.path.join(os.path.dirname(__file__), "higher_tasks.json")
    if os.path.exists(json_path):
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"mathan": [], "analyt": []}

TASKS_DATA = load_tasks()

# Теория математического анализа (полная версия)
MATHAN_THEORY = """
МАТЕМАТИЧЕСКИЙ АНАЛИЗ (ПОЛНАЯ ТЕОРИЯ)

1. ПРЕДЕЛ ФУНКЦИИ
Определение по Коши: lim_{x→a} f(x) = A ⇔ ∀ε>0 ∃δ>0: 0<|x-a|<δ ⇒ |f(x)-A|<ε

2. ПЕРВЫЙ ЗАМЕЧАТЕЛЬНЫЙ ПРЕДЕЛ
lim_{x→0} sin x / x = 1

3. ВТОРОЙ ЗАМЕЧАТЕЛЬНЫЙ ПРЕДЕЛ
lim_{x→∞} (1 + 1/x)ˣ = e

4. ПРОИЗВОДНАЯ
f'(x) = lim_{Δx→0} (f(x+Δx)-f(x))/Δx

5. ПРАВИЛА ДИФФЕРЕНЦИРОВАНИЯ
(u±v)' = u'±v'
(uv)' = u'v+uv'
(u/v)' = (u'v-uv')/v²

6. ПРАВИЛО ЛОПИТАЛЯ
lim f/g = lim f'/g' (при неопределённостях 0/0 или ∞/∞)

7. ФОРМУЛА ТЕЙЛОРА
f(x) = f(a) + f'(a)(x-a) + f''(a)(x-a)²/2! + ... + f⁽ⁿ⁾(a)(x-a)ⁿ/n! + o((x-a)ⁿ)

8. ФОРМУЛА МАКЛОРЕНА
eˣ = 1 + x + x²/2! + ... + xⁿ/n! + o(xⁿ)
sin x = x - x³/3! + x⁵/5! - ... + o(xⁿ)
cos x = 1 - x²/2! + x⁴/4! - ... + o(xⁿ)

9. ТЕОРЕМА ФЕРМА
Если x₀ — точка экстремума и f'(x₀) существует, то f'(x₀)=0

10. ТЕОРЕМА ЛАГРАНЖА
f(b)-f(a) = f'(c)(b-a)

11. ЭКВИВАЛЕНТНЫЕ БЕСКОНЕЧНО МАЛЫЕ
sin x ~ x, ln(1+x) ~ x, eˣ-1 ~ x, 1-cos x ~ x²/2
"""

# Теория аналитической геометрии
ANALYT_THEORY = """
АНАЛИТИЧЕСКАЯ ГЕОМЕТРИЯ (ПОЛНАЯ ТЕОРИЯ)

1. СКАЛЯРНОЕ ПРОИЗВЕДЕНИЕ
a·b = |a||b|cos φ = a_x b_x + a_y b_y + a_z b_z

2. ВЕКТОРНОЕ ПРОИЗВЕДЕНИЕ
|a×b| = |a||b|sin φ

3. ПРЯМАЯ НА ПЛОСКОСТИ
Ax + By + C = 0 — общее уравнение
y = kx + b — уравнение с угловым коэффициентом

4. ЭЛЛИПС
x²/a² + y²/b² = 1 (a > b > 0)
Фокусы: (±c,0), c² = a²-b²

5. ГИПЕРБОЛА
x²/a² - y²/b² = 1
Фокусы: (±c,0), c² = a²+b²
Асимптоты: y = ±(b/a)x

6. ПАРАБОЛА
y² = 2px
Фокус: (p/2, 0), директриса: x = -p/2
"""

# Формирование практики из JSON
HIGHER_PRACTICE = {
    "mathan": {task["title"]: f"{task['task']}|||{task['solution']}" for task in TASKS_DATA.get("mathan", [])},
    "analyt": {task["title"]: f"{task['task']}|||{task['solution']}" for task in TASKS_DATA.get("analyt", [])}
}

# Для обратной совместимости
def get_task_by_id(section, task_id):
    tasks = TASKS_DATA.get(section, [])
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None