import sys
import json
import os
import random
from datetime import datetime
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
import matplotlib

matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

from higher_block import MATHAN_THEORY, ANALYT_THEORY, HIGHER_PRACTICE

matplotlib.rcParams['mathtext.fontset'] = 'stix'
matplotlib.rcParams['font.family'] = 'STIXGeneral'

# ==================== ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ====================

VERSION = "0.1"

GUIDE_TEXT = """
🤖 ДОБРО ПОЖАЛОВАТЬ В ЕГЭ+!

Я ваш виртуальный помощник в изучении математики.

Основные разделы:

1. ЕГЭ Математика - 12 типовых заданий с теорией и практикой
2. Математический анализ - пределы, производные, интегралы
3. Аналитическая геометрия - векторы, кривые второго порядка

Как пользоваться:
- Выберите раздел на главном экране
- Для ЕГЭ: выберите номер задания 1-12
- Для Высшей математики: выберите Теорию или Практику
- В практикуме можно составить случайный вариант из 5 заданий

Ваши данные сохраняются в аккаунте. Удачи в обучении! 🎓
"""

# ==================== СОВРЕМЕННЫЕ СТИЛИ ====================

LIGHT_STYLE = """
QWidget {
    background-color: #f5f7fa;
    color: #1a202c;
    font-family: 'Segoe UI', 'Inter', -apple-system, sans-serif;
}
QMainWindow { background-color: #f5f7fa; }
QScrollArea { background-color: transparent; border: none; }
QScrollBar:vertical {
    background: #e2e8f0;
    width: 6px;
    border-radius: 3px;
}
QScrollBar::handle:vertical {
    background: #94a3b8;
    border-radius: 3px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover { background: #64748b; }
QTextEdit {
    background-color: white;
    border-radius: 16px;
    padding: 16px;
    border: 1px solid #e2e8f0;
    font-size: 13px;
    line-height: 1.5;
}
QLineEdit {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #e2e8f0;
    font-size: 14px;
}
QLineEdit:focus { border: 2px solid #4a90e2; background-color: #fefefe; }
QComboBox {
    background-color: white;
    border-radius: 12px;
    padding: 10px;
    border: 1px solid #e2e8f0;
    font-size: 14px;
}
QComboBox:hover { border-color: #94a3b8; }
QTabWidget::pane {
    background: white;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
}
QTabBar::tab {
    background: #f1f5f9;
    padding: 12px 24px;
    margin: 0 4px;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    font-size: 13px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background: white;
    color: #4a90e2;
    border-bottom: 2px solid #4a90e2;
}
QMessageBox {
    background-color: white;
    border-radius: 16px;
}
"""

DARK_STYLE = """
QWidget {
    background-color: #0f172a;
    color: #e2e8f0;
    font-family: 'Segoe UI', 'Inter', -apple-system, sans-serif;
}
QMainWindow { background-color: #0f172a; }
QScrollArea { background-color: transparent; border: none; }
QScrollBar:vertical {
    background: #1e293b;
    width: 6px;
    border-radius: 3px;
}
QScrollBar::handle:vertical {
    background: #475569;
    border-radius: 3px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover { background: #64748b; }
QTextEdit {
    background-color: #1e293b;
    border-radius: 16px;
    padding: 16px;
    border: 1px solid #334155;
    color: #e2e8f0;
    font-size: 13px;
}
QLineEdit {
    background-color: #1e293b;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #334155;
    color: #e2e8f0;
    font-size: 14px;
}
QLineEdit:focus { border: 2px solid #4a90e2; background-color: #263445; }
QComboBox {
    background-color: #1e293b;
    border-radius: 12px;
    padding: 10px;
    border: 1px solid #334155;
    color: #e2e8f0;
    font-size: 14px;
}
QComboBox:hover { border-color: #64748b; }
QTabWidget::pane {
    background: #1e293b;
    border-radius: 16px;
    border: 1px solid #334155;
}
QTabBar::tab {
    background: #0f172a;
    padding: 12px 24px;
    margin: 0 4px;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    color: #94a3b8;
}
QTabBar::tab:selected {
    background: #1e293b;
    color: #4a90e2;
    border-bottom: 2px solid #4a90e2;
}
QMessageBox {
    background-color: #1e293b;
    border-radius: 16px;
}
"""

SYSTEM_STYLE = """
QWidget {
    background-color: #1a1b26;
    color: #c0caf5;
    font-family: 'Segoe UI', 'Inter', -apple-system, sans-serif;
}
QMainWindow { background-color: #1a1b26; }
QScrollArea { background-color: transparent; border: none; }
QScrollBar:vertical {
    background: #24283b;
    width: 6px;
    border-radius: 3px;
}
QScrollBar::handle:vertical {
    background: #3b4261;
    border-radius: 3px;
}
QTextEdit {
    background-color: #24283b;
    border-radius: 16px;
    padding: 16px;
    border: 1px solid #2d3348;
    color: #c0caf5;
}
QLineEdit {
    background-color: #24283b;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #2d3348;
    color: #c0caf5;
}
QLineEdit:focus { border: 2px solid #7aa2f7; }
QComboBox {
    background-color: #24283b;
    border-radius: 12px;
    padding: 10px;
    border: 1px solid #2d3348;
    color: #c0caf5;
}
QTabWidget::pane {
    background: #24283b;
    border-radius: 16px;
    border: 1px solid #2d3348;
}
QTabBar::tab {
    background: #1a1b26;
    padding: 12px 24px;
    margin: 0 4px;
    color: #565f89;
}
QTabBar::tab:selected {
    background: #24283b;
    color: #7aa2f7;
    border-bottom: 2px solid #7aa2f7;
}
"""


# ==================== АНИМИРОВАННЫЕ ВИДЖЕТЫ ====================

class AnimatedButton(QPushButton):
    """Кнопка с анимацией при наведении"""

    def __init__(self, text, color="#4a90e2", parent=None):
        super().__init__(text, parent)
        self.color = color
        self.setFixedHeight(52)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet(self.get_style(False))

    def get_style(self, hover):
        color = self.color
        if hover:
            return f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 {self.darken_color(color, 0.85)}, 
                        stop:1 {self.lighten_color(color, 1.05)});
                    color: white;
                    font-size: 14px;
                    font-weight: 600;
                    border-radius: 26px;
                    padding: 12px;
                    border: none;
                }}
            """
        else:
            return f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 {color}, stop:1 {self.lighten_color(color, 1.15)});
                    color: white;
                    font-size: 14px;
                    font-weight: 600;
                    border-radius: 26px;
                    padding: 12px;
                    border: none;
                }}
            """

    def lighten_color(self, color, factor):
        color = color.lstrip('#')
        r = min(255, int(int(color[0:2], 16) * factor))
        g = min(255, int(int(color[2:4], 16) * factor))
        b = min(255, int(int(color[4:6], 16) * factor))
        return f"#{r:02x}{g:02x}{b:02x}"

    def darken_color(self, color, factor):
        color = color.lstrip('#')
        r = int(int(color[0:2], 16) * factor)
        g = int(int(color[2:4], 16) * factor)
        b = int(int(color[4:6], 16) * factor)
        return f"#{r:02x}{g:02x}{b:02x}"

    def enterEvent(self, event):
        self.setStyleSheet(self.get_style(True))
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setStyleSheet(self.get_style(False))
        super().leaveEvent(event)


class BackButton(AnimatedButton):
    def __init__(self, parent=None):
        super().__init__("← Назад", "#64748b", parent)
        self.setFixedWidth(100)


class MathTextEdit(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)

    def setMathText(self, text):
        self.setPlainText(text)


class StatsWidget(QWidget):
    """Виджет со статистикой пользователя"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setSpacing(15)

        self.stats = {
            "tasks": {"value": "0", "label": "Заданий\nвыполнено", "icon": "📝"},
            "score": {"value": "0", "label": "Общий\nбалл", "icon": "⭐"},
            "days": {"value": "0", "label": "Дней\nподряд", "icon": "🔥"}
        }

        for key, data in self.stats.items():
            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background-color: rgba(255,255,255,0.8);
                    border-radius: 16px;
                    padding: 10px;
                }
            """)
            card_layout = QVBoxLayout(card)

            icon_label = QLabel(data["icon"])
            icon_label.setStyleSheet("font-size: 24px;")
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            card_layout.addWidget(icon_label)

            value_label = QLabel(data["value"])
            value_label.setStyleSheet("font-size: 20px; font-weight: bold;")
            value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            value_label.setObjectName(f"{key}_value")
            card_layout.addWidget(value_label)

            label_label = QLabel(data["label"])
            label_label.setStyleSheet("font-size: 10px; color: #666;")
            label_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            card_layout.addWidget(label_label)

            layout.addWidget(card)

            self.stats[key]["widget"] = value_label

    def update_stats(self, tasks, score, days):
        self.stats["tasks"]["widget"].setText(str(tasks))
        self.stats["score"]["widget"].setText(str(score))
        self.stats["days"]["widget"].setText(str(days))


# ==================== КЛАССЫ ДЛЯ РЕГИСТРАЦИИ ====================

class User:
    users_db = {}
    current_user = None

    @classmethod
    def register(cls, username, password, email):
        if username in cls.users_db:
            return False, "Пользователь уже существует"
        cls.users_db[username] = {
            "password": password,
            "email": email,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "stats": {
                "tasks_completed": 0,
                "correct_answers": 0,
                "total_score": 0,
                "streak_days": 0
            }
        }
        cls.save_users()
        return True, "Регистрация успешна!"

    @classmethod
    def login(cls, username, password):
        if username not in cls.users_db:
            return False, "Пользователь не найден"
        if cls.users_db[username]["password"] != password:
            return False, "Неверный пароль"
        cls.current_user = username
        return True, f"Добро пожаловать, {username}!"

    @classmethod
    def save_users(cls):
        with open("users.json", "w", encoding="utf-8") as f:
            json.dump(cls.users_db, f, ensure_ascii=False, indent=2)

    @classmethod
    def load_users(cls):
        if os.path.exists("users.json"):
            with open("users.json", "r", encoding="utf-8") as f:
                cls.users_db = json.load(f)

    @classmethod
    def get_stats(cls):
        if cls.current_user:
            return cls.users_db[cls.current_user]["stats"]
        return None


class AuthDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("🔐 Аккаунт")
        self.setModal(True)
        self.setMinimumSize(400, 500)
        self.setStyleSheet("QDialog { background-color: #f5f7fa; border-radius: 20px; }")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        title = QLabel("📝 Вход / Регистрация")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #4a90e2;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("QTabBar::tab { padding: 10px; }")

        login_tab = self.create_login_tab()
        self.tab_widget.addTab(login_tab, "Вход")

        register_tab = self.create_register_tab()
        self.tab_widget.addTab(register_tab, "Регистрация")

        layout.addWidget(self.tab_widget)

        close_btn = AnimatedButton("Закрыть", "#64748b")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

    def create_login_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 30, 20, 30)

        layout.addWidget(QLabel("👤 Логин:"))
        self.login_username = QLineEdit()
        self.login_username.setPlaceholderText("Введите логин")
        layout.addWidget(self.login_username)

        layout.addWidget(QLabel("🔒 Пароль:"))
        self.login_password = QLineEdit()
        self.login_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_password.setPlaceholderText("Введите пароль")
        layout.addWidget(self.login_password)

        layout.addSpacing(20)

        login_btn = AnimatedButton("Войти", "#4a90e2")
        login_btn.clicked.connect(self.do_login)
        layout.addWidget(login_btn)

        layout.addStretch()
        return tab

    def create_register_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 30, 20, 30)

        layout.addWidget(QLabel("👤 Логин:"))
        self.reg_username = QLineEdit()
        self.reg_username.setPlaceholderText("Придумайте логин (мин. 3 символа)")
        layout.addWidget(self.reg_username)

        layout.addWidget(QLabel("📧 Email:"))
        self.reg_email = QLineEdit()
        self.reg_email.setPlaceholderText("your@email.com")
        layout.addWidget(self.reg_email)

        layout.addWidget(QLabel("🔒 Пароль:"))
        self.reg_password = QLineEdit()
        self.reg_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_password.setPlaceholderText("Придумайте пароль (мин. 4 символа)")
        layout.addWidget(self.reg_password)

        layout.addWidget(QLabel("🔒 Подтверждение пароля:"))
        self.reg_password2 = QLineEdit()
        self.reg_password2.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_password2.setPlaceholderText("Повторите пароль")
        layout.addWidget(self.reg_password2)

        layout.addSpacing(20)

        register_btn = AnimatedButton("Зарегистрироваться", "#27ae60")
        register_btn.clicked.connect(self.do_register)
        layout.addWidget(register_btn)

        layout.addStretch()
        return tab

    def do_login(self):
        username = self.login_username.text().strip()
        password = self.login_password.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return

        success, message = User.login(username, password)
        if success:
            QMessageBox.information(self, "Успех", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", message)

    def do_register(self):
        username = self.reg_username.text().strip()
        email = self.reg_email.text().strip()
        password = self.reg_password.text().strip()
        password2 = self.reg_password2.text().strip()

        if not username or not email or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля!")
            return

        if len(username) < 3:
            QMessageBox.warning(self, "Ошибка", "Логин должен содержать минимум 3 символа!")
            return

        if len(password) < 4:
            QMessageBox.warning(self, "Ошибка", "Пароль должен содержать минимум 4 символа!")
            return

        if password != password2:
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают!")
            return

        if "@" not in email or "." not in email:
            QMessageBox.warning(self, "Ошибка", "Введите корректный email!")
            return

        success, message = User.register(username, password, email)
        if success:
            QMessageBox.information(self, "Успех", message)
            self.login_username.setText(username)
            self.login_password.setText(password)
            self.tab_widget.setCurrentIndex(0)
        else:
            QMessageBox.warning(self, "Ошибка", message)


# ==================== ДАННЫЕ ДЛЯ ЕГЭ ====================

EG_TASKS = {
    "Задание 1 (Планиметрия)": {
        "title": "Планиметрия",
        "theory": "📐 ПЛАНИМЕТРИЯ — раздел геометрии, изучающий фигуры на плоскости.\n\nОСНОВНЫЕ ФОРМУЛЫ:\n\n1. Треугольник:\n   • Площадь: S = ½·a·h\n   • Теорема Пифагора: c² = a² + b²\n\n2. Окружность:\n   • Длина: C = 2πR\n   • Площадь круга: S = πR²\n\n3. Четырёхугольники:\n   • Прямоугольник: S = ab\n   • Параллелограмм: S = a·h",
        "task": "В прямоугольном треугольнике катеты равны 3 и 4. Найдите гипотенузу и площадь.",
        "solution": "Гипотенуза: c = √(3²+4²) = 5\nПлощадь: S = ½·3·4 = 6"
    },
    "Задание 2 (Векторы)": {
        "title": "Векторы",
        "theory": "➡️ ВЕКТОРЫ — направленные отрезки.\n\n1. Координаты вектора: AB = (x₂-x₁, y₂-y₁)\n2. Длина вектора: |a| = √(a_x² + a_y²)\n3. Скалярное произведение: a·b = a_x·b_x + a_y·b_y",
        "task": "Даны векторы a(1,2,3) и b(4,5,6). Найдите скалярное произведение.",
        "solution": "a·b = 1·4 + 2·5 + 3·6 = 4 + 10 + 18 = 32"
    },
    "Задание 3 (Стереометрия)": {
        "title": "Стереометрия",
        "theory": "📦 СТЕРЕОМЕТРИЯ — геометрия в пространстве.\n\n1. Куб: V = a³, S = 6a²\n2. Цилиндр: V = πR²h\n3. Шар: V = ⁴⁄₃·πR³",
        "task": "Найдите объём куба с ребром 5 см.",
        "solution": "V = 5³ = 125 см³"
    },
    "Задание 4 (Теория вероятностей)": {
        "title": "Теория вероятностей",
        "theory": "🎲 ТЕОРИЯ ВЕРОЯТНОСТЕЙ\n\nP(A) = m/n\nP(A∪B) = P(A) + P(B) - P(A∩B)",
        "task": "Бросают игральный кубик. Найдите вероятность выпадения чётного числа.",
        "solution": "3/6 = 0,5"
    },
    "Задание 5 (Теория вероятностей повышенной сложности)": {
        "title": "Теория вероятностей (повышенный уровень)",
        "theory": "🎲 ФОРМУЛА БЕРНУЛЛИ\n\nP_n(k) = C_n^k·p^k·q^{n-k}",
        "task": "Вероятность попадания 0,8. Найти вероятность 3 попаданий из 5.",
        "solution": "P = C₅³·0,8³·0,2² = 10·0,512·0,04 = 0,2048"
    },
    "Задание 6 (Уравнения)": {
        "title": "Уравнения",
        "theory": "✏️ КВАДРАТНЫЕ УРАВНЕНИЯ\n\nax² + bx + c = 0\nD = b² - 4ac\nx = (-b ± √D)/(2a)",
        "task": "Решите уравнение x² - 5x + 6 = 0",
        "solution": "x₁ = 2, x₂ = 3"
    },
    "Задание 7 (Вычисления и преобразования)": {
        "title": "Вычисления и преобразования",
        "theory": "🧮 ФОРМУЛЫ СОКРАЩЁННОГО УМНОЖЕНИЯ\n\n(a+b)² = a²+2ab+b²\n(a-b)² = a²-2ab+b²\na²-b² = (a-b)(a+b)",
        "task": "Упростите (a²·a³)/a⁴",
        "solution": "a⁵/a⁴ = a"
    },
    "Задание 8 (Производная и первообразная)": {
        "title": "Производная и первообразная",
        "theory": "📈 ПРОИЗВОДНАЯ\n\n(xⁿ)' = n·xⁿ⁻¹\n(sin x)' = cos x\n(eˣ)' = eˣ",
        "task": "Найдите производную f(x) = x³·sin x",
        "solution": "f'(x) = 3x²·sin x + x³·cos x"
    },
    "Задание 9 (Прикладные задачи)": {
        "title": "Прикладные задачи",
        "theory": "🏭 ЗАДАЧИ НА ПРОЦЕНТЫ\n\nA = A₀·(1 ± p/100)",
        "task": "Цена товара 5000р, +10%, затем -10%",
        "solution": "5500 - 550 = 4950р"
    },
    "Задание 10 (Текстовые задачи)": {
        "title": "Текстовые задачи",
        "theory": "📝 ЗАДАЧИ НА ДВИЖЕНИЕ\n\ns = v·t",
        "task": "Пешеход 5 км/ч, через 2 часа велосипедист 15 км/ч. Через сколько часов догонит?",
        "solution": "5(t+2)=15t → t=1 час"
    },
    "Задание 11 (Графики функций)": {
        "title": "Графики функций",
        "theory": "📊 КВАДРАТИЧНАЯ ФУНКЦИЯ\n\ny = ax²+bx+c\nВершина: x₀ = -b/(2a)",
        "task": "Найдите вершину параболы y = x² - 4x + 3",
        "solution": "x₀ = 2, y₀ = -1, вершина (2,-1)"
    },
    "Задание 12 (Производная и экстремумы)": {
        "title": "Производная и экстремумы",
        "theory": "🎯 ЭКСТРЕМУМЫ\n\nf'(x₀)=0 — необходимое условие\nПри переходе через x₀:\n• + на - → максимум\n• - на + → минимум",
        "task": "Найдите точку минимума f(x) = x³ - 3x² + 2",
        "solution": "x = 2"
    }
}


# ==================== ОСНОВНЫЕ СТРАНИЦЫ ====================

class MainMenuPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(25, 40, 25, 30)

        # Логотип и заголовок
        logo_label = QLabel("📚✨")
        logo_label.setStyleSheet("font-size: 56px;")
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(logo_label)

        title = QLabel("ЕГЭ+")
        title.setStyleSheet("""
            font-size: 38px;
            font-weight: 800;
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #4a90e2, stop:1 #357abd);
            background-clip: text;
            color: transparent;
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("Платформа для изучения математики")
        subtitle.setStyleSheet("font-size: 12px; color: #888;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle)

        layout.addSpacing(20)

        # Статистика (если пользователь авторизован)
        self.stats_widget = StatsWidget()
        self.stats_widget.setVisible(False)
        layout.addWidget(self.stats_widget)

        layout.addSpacing(20)

        # Кнопки разделов
        btn_eg = AnimatedButton("📐 ЕГЭ Математика", "#3498db")
        btn_eg.clicked.connect(lambda: self.app.navigate_to("eg"))
        layout.addWidget(btn_eg)

        btn_higher = AnimatedButton("📊 Высшая математика", "#27ae60")
        btn_higher.clicked.connect(lambda: self.app.navigate_to("higher_main"))
        layout.addWidget(btn_higher)

        layout.addSpacing(15)

        # Кнопка гайда (робот) - на главной странице
        btn_guide = AnimatedButton("🤖 Гайд", "#e67e22")
        btn_guide.clicked.connect(lambda: self.app.navigate_to("guide"))
        layout.addWidget(btn_guide)

        btn_profile = AnimatedButton("👤 Профиль", "#9b59b6")
        btn_profile.clicked.connect(self.show_profile)
        layout.addWidget(btn_profile)

        btn_settings = AnimatedButton("⚙️ Настройки", "#64748b")
        btn_settings.clicked.connect(lambda: self.app.navigate_to("settings"))
        layout.addWidget(btn_settings)

        layout.addStretch()

        # Версия
        version = QLabel(f"Версия {VERSION}")
        version.setStyleSheet("font-size: 10px; color: #aaa;")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(version)

        self.setLayout(layout)

        # Обновляем статистику при входе
        self.update_stats()

    def update_stats(self):
        stats = User.get_stats()
        if stats:
            self.stats_widget.update_stats(
                stats.get("tasks_completed", 0),
                stats.get("total_score", 0),
                stats.get("streak_days", 0)
            )
            self.stats_widget.setVisible(True)

    def show_profile(self):
        if User.current_user:
            user_data = User.users_db[User.current_user]
            stats = user_data["stats"]
            profile_text = f"""
👤 ПРОФИЛЬ

Имя пользователя: {User.current_user}
Email: {user_data["email"]}
Дата регистрации: {user_data["created_at"]}

📊 СТАТИСТИКА:
• Выполнено заданий: {stats["tasks_completed"]}
• Правильных ответов: {stats["correct_answers"]}
• Общий балл: {stats["total_score"]}
• Дней подряд: {stats["streak_days"]}
            """
            QMessageBox.information(self, "Профиль", profile_text)
        else:
            auth_dialog = AuthDialog(self)
            if auth_dialog.exec():
                if User.current_user:
                    QMessageBox.information(self, "Успех", f"Добро пожаловать, {User.current_user}!")
                    self.update_stats()


class EGPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        title = QLabel("📐 ЕГЭ Математика")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-top: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addSpacing(20)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")

        tasks_widget = QWidget()
        tasks_layout = QGridLayout(tasks_widget)
        tasks_layout.setSpacing(12)

        task_names = list(EG_TASKS.keys())
        for i, task_name in enumerate(task_names):
            btn = AnimatedButton(f"{i + 1}. {task_name}", "#4a90e2")
            btn.clicked.connect(lambda checked, idx=i: self.show_task(idx))
            tasks_layout.addWidget(btn, i // 2, i % 2)

        scroll.setWidget(tasks_widget)
        layout.addWidget(scroll)

        self.setLayout(layout)

    def show_task(self, index):
        task_names = list(EG_TASKS.keys())
        task_data = EG_TASKS[task_names[index]]
        self.app.task_display_page.set_task(
            task_data["title"],
            task_data["theory"],
            task_data["task"],
            task_data["solution"]
        )
        self.app.navigate_to("task_display")


class HigherMainPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(25, 25, 25, 25)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        title = QLabel("📊 Высшая математика")
        title.setStyleSheet("font-size: 28px; font-weight: bold; margin-top: 20px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addSpacing(40)

        btn_mathan = AnimatedButton("📈 Математический анализ", "#e67e22")
        btn_mathan.clicked.connect(lambda: self.app.navigate_to("mathan"))
        layout.addWidget(btn_mathan)

        btn_analyt = AnimatedButton("📐 Аналитическая геометрия", "#9b59b6")
        btn_analyt.clicked.connect(lambda: self.app.navigate_to("analyt"))
        layout.addWidget(btn_analyt)

        layout.addStretch()
        self.setLayout(layout)


class MathAnalysisPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("higher_main"))
        layout.addWidget(back_btn)

        title = QLabel("📈 Математический анализ")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-top: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        layout.addSpacing(20)

        fig = Figure(figsize=(5, 3.5), dpi=100, facecolor='#f5f7fa')
        canvas = FigureCanvas(fig)
        ax = fig.add_subplot(111)
        ax.set_facecolor('#f5f7fa')
        x = np.linspace(-np.pi, np.pi, 1000)
        y = np.sin(x) / x
        y[np.isnan(y)] = 1
        ax.plot(x, y, '#3498db', linewidth=3)
        ax.axhline(y=1, color='#e74c3c', linestyle='--', linewidth=2)
        ax.grid(True, alpha=0.3)
        ax.set_title('Первый замечательный предел', fontsize=12, fontweight='bold')
        canvas.draw()
        layout.addWidget(canvas)

        layout.addSpacing(20)

        btn_theory = AnimatedButton("📖 Полная теория", "#3498db")
        btn_theory.clicked.connect(lambda: self.app.show_higher_theory("mathan"))
        layout.addWidget(btn_theory)

        btn_practice = AnimatedButton("✏️ Практика", "#27ae60")
        btn_practice.clicked.connect(lambda: self.app.show_higher_practice("mathan"))
        layout.addWidget(btn_practice)

        layout.addStretch()
        self.setLayout(layout)


class AnalyticGeometryPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("higher_main"))
        layout.addWidget(back_btn)

        title = QLabel("📐 Аналитическая геометрия")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-top: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        tabs = QTabWidget()

        ellipse_tab = self.create_ellipse_tab()
        tabs.addTab(ellipse_tab, "Эллипс")

        hyperbola_tab = self.create_hyperbola_tab()
        tabs.addTab(hyperbola_tab, "Гипербола")

        parabola_tab = self.create_parabola_tab()
        tabs.addTab(parabola_tab, "Парабола")

        layout.addWidget(tabs)
        layout.addSpacing(15)

        btn_theory = AnimatedButton("📖 Полная теория", "#3498db")
        btn_theory.clicked.connect(lambda: self.app.show_higher_theory("analyt"))
        layout.addWidget(btn_theory)

        btn_practice = AnimatedButton("✏️ Практика", "#27ae60")
        btn_practice.clicked.connect(lambda: self.app.show_higher_practice("analyt"))
        layout.addWidget(btn_practice)

        self.setLayout(layout)

    def create_ellipse_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("Эллипс: x²/4 + y²/9 = 1"))

        self.ellipse_fig = Figure(figsize=(5, 4), dpi=100, facecolor='#f5f7fa')
        self.ellipse_canvas = FigureCanvas(self.ellipse_fig)
        layout.addWidget(self.ellipse_canvas)

        self.ellipse_fig.clear()
        ax = self.ellipse_fig.add_subplot(111)
        ax.set_facecolor('#f5f7fa')
        t = np.linspace(0, 2 * np.pi, 200)
        x = 2 * np.cos(t)
        y = 3 * np.sin(t)
        ax.plot(x, y, '#3498db', linewidth=3)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_title('Эллипс: x²/4 + y²/9 = 1')
        ax.set_xlim(-3.5, 3.5)
        ax.set_ylim(-3.5, 3.5)
        self.ellipse_canvas.draw()

        return tab

    def create_hyperbola_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("Гипербола: x²/4 - y²/9 = 1"))

        self.hyperbola_fig = Figure(figsize=(5, 4), dpi=100, facecolor='#f5f7fa')
        self.hyperbola_canvas = FigureCanvas(self.hyperbola_fig)
        layout.addWidget(self.hyperbola_canvas)

        self.hyperbola_fig.clear()
        ax = self.hyperbola_fig.add_subplot(111)
        ax.set_facecolor('#f5f7fa')
        x = np.linspace(-4, 4, 1000)
        a, b = 2, 3
        mask = x ** 2 / a ** 2 - 1 >= 0
        if np.any(mask):
            y_pos = b * np.sqrt(x[mask] ** 2 / a ** 2 - 1)
            y_neg = -b * np.sqrt(x[mask] ** 2 / a ** 2 - 1)
            ax.plot(x[mask], y_pos, '#e74c3c', linewidth=3)
            ax.plot(x[mask], y_neg, '#e74c3c', linewidth=3)
        ax.grid(True, alpha=0.3)
        ax.set_title('Гипербола: x²/4 - y²/9 = 1')
        ax.set_xlim(-4, 4)
        ax.set_ylim(-4, 4)
        self.hyperbola_canvas.draw()

        return tab

    def create_parabola_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("Парабола: y² = 4x"))

        self.parabola_fig = Figure(figsize=(5, 4), dpi=100, facecolor='#f5f7fa')
        self.parabola_canvas = FigureCanvas(self.parabola_fig)
        layout.addWidget(self.parabola_canvas)

        self.parabola_fig.clear()
        ax = self.parabola_fig.add_subplot(111)
        ax.set_facecolor('#f5f7fa')
        p = 2
        y = np.linspace(-3, 3, 200)
        x = y ** 2 / (2 * p)
        ax.plot(x, y, '#27ae60', linewidth=3)
        ax.grid(True, alpha=0.3)
        ax.set_title('Парабола: y² = 4x')
        ax.set_xlim(-1, 5)
        ax.set_ylim(-3.5, 3.5)
        self.parabola_canvas.draw()

        return tab


class TheoryPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        self.title_label = QLabel("Теория")
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin: 15px 0;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none;")

        self.text_edit = MathTextEdit()
        self.scroll.setWidget(self.text_edit)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    def set_content(self, title, content):
        self.title_label.setText(title)
        self.text_edit.setPlainText(content)


class PracticePage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        self.title_label = QLabel("Практика")
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin: 15px 0;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none;")

        self.tasks_widget = QWidget()
        self.tasks_layout = QVBoxLayout(self.tasks_widget)
        self.tasks_layout.setSpacing(12)
        self.scroll.setWidget(self.tasks_widget)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    def set_practice(self, practice_data, title):
        self.title_label.setText(title)

        for i in reversed(range(self.tasks_layout.count())):
            w = self.tasks_layout.itemAt(i).widget()
            if w:
                w.deleteLater()

        for task_name, task_content in practice_data.items():
            card = QFrame()
            card.setStyleSheet("background-color: white; border-radius: 16px; padding: 16px; margin: 5px;")
            card_layout = QVBoxLayout(card)

            task_label = QLabel(f"📌 {task_name}")
            task_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #2c3e50;")
            task_label.setWordWrap(True)
            card_layout.addWidget(task_label)

            solve_btn = AnimatedButton("Показать решение", "#27ae60")
            solve_btn.clicked.connect(lambda checked, t=task_content: self.app.show_task(t))
            card_layout.addWidget(solve_btn)

            self.tasks_layout.addWidget(card)

        btn_variant = AnimatedButton("🎲 Составить случайный вариант (5 заданий)", "#e67e22")
        btn_variant.clicked.connect(lambda: self.make_random_variant(practice_data, title))
        self.tasks_layout.addWidget(btn_variant)

        self.tasks_layout.addStretch()

    def make_random_variant(self, practice_data, title):
        tasks = list(practice_data.items())
        variant = random.sample(tasks, min(5, len(tasks)))

        variant_text = f"🎲 СЛУЧАЙНЫЙ ВАРИАНТ ИЗ {title} (5 заданий)\n\n"
        for i, (name, content) in enumerate(variant, 1):
            variant_text += f"{i}. {name}\n"
            if "|||" in content:
                variant_text += f"   Решение: {content.split('|||')[1]}\n\n"
            else:
                variant_text += f"   Решение: {content}\n\n"

        self.app.task_page.set_task(f"Случайный вариант|||{variant_text}")
        self.app.navigate_to("task")


class TaskPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = AnimatedButton("← Назад к списку", "#64748b")
        back_btn.clicked.connect(lambda: self.app.navigate_to("practice"))
        layout.addWidget(back_btn)

        self.card = QFrame()
        self.card.setStyleSheet("background-color: white; border-radius: 20px; padding: 20px; margin-top: 20px;")
        card_layout = QVBoxLayout(self.card)

        self.title_label = QLabel("Задача")
        self.title_label.setStyleSheet("font-size: 22px; font-weight: bold; color: #2c3e50;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(self.title_label)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none;")

        self.text_edit = MathTextEdit()
        self.scroll.setWidget(self.text_edit)
        card_layout.addWidget(self.scroll)

        self.solution_btn = AnimatedButton("💡 Показать решение", "#27ae60")
        self.solution_btn.clicked.connect(self.show_solution)
        card_layout.addWidget(self.solution_btn)

        layout.addWidget(self.card)
        self.setLayout(layout)

        self.current_task = ""
        self.solution_text = ""
        self.solution_shown = False

    def set_task(self, task_text):
        if "|||" in task_text:
            parts = task_text.split("|||")
            self.current_task = parts[0]
            self.solution_text = parts[1]
        else:
            self.current_task = task_text
            self.solution_text = task_text

        self.text_edit.setPlainText(f"📝 ЗАДАЧА:\n\n{self.current_task}")
        self.solution_btn.setText("💡 Показать решение")
        self.solution_btn.setEnabled(True)
        self.solution_shown = False

    def show_solution(self):
        if not self.solution_shown:
            self.text_edit.setPlainText(f"📝 ЗАДАЧА:\n\n{self.current_task}\n\n✅ РЕШЕНИЕ:\n\n{self.solution_text}")
            self.solution_btn.setText("✅ Решение показано")
            self.solution_shown = True


class TaskDisplayPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("eg"))
        layout.addWidget(back_btn)

        self.title_label = QLabel("Задание")
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin: 15px 0;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("border: none;")

        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.scroll.setWidget(self.content_widget)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    def set_task(self, task_title, theory, task, solution):
        self.title_label.setText(task_title)

        for i in reversed(range(self.content_layout.count())):
            w = self.content_layout.itemAt(i).widget()
            if w:
                w.deleteLater()

        theory_card = QFrame()
        theory_card.setStyleSheet("background-color: white; border-radius: 20px; padding: 20px; margin-bottom: 20px;")
        theory_layout = QVBoxLayout(theory_card)

        theory_title = QLabel("📖 Теория")
        theory_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #4a90e2;")
        theory_layout.addWidget(theory_title)

        theory_text = MathTextEdit()
        theory_text.setPlainText(theory)
        theory_layout.addWidget(theory_text)

        self.content_layout.addWidget(theory_card)

        practice_card = QFrame()
        practice_card.setStyleSheet("background-color: white; border-radius: 20px; padding: 20px;")
        practice_layout = QVBoxLayout(practice_card)

        practice_title = QLabel("✏️ Задача для решения")
        practice_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #27ae60;")
        practice_layout.addWidget(practice_title)

        self.practice_text = MathTextEdit()
        self.practice_text.setPlainText(task)
        practice_layout.addWidget(self.practice_text)

        self.solution_btn = AnimatedButton("💡 Показать решение", "#27ae60")
        self.solution_btn.clicked.connect(lambda: self.show_solution(solution))
        practice_layout.addWidget(self.solution_btn)

        self.content_layout.addWidget(practice_card)

        self.current_solution = solution
        self.solution_shown = False

    def show_solution(self, solution):
        if not self.solution_shown:
            self.practice_text.setPlainText(f"ЗАДАЧА:\n{self.practice_text.toPlainText()}\n\n✅ РЕШЕНИЕ:\n{solution}")
            self.solution_btn.setText("✅ Решение показано")
            self.solution_shown = True


class GuidePage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        card = QFrame()
        card.setStyleSheet("background-color: white; border-radius: 25px; padding: 30px; margin-top: 20px;")
        card_layout = QVBoxLayout(card)

        robot_label = QLabel("🤖")
        robot_label.setStyleSheet("font-size: 64px;")
        robot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(robot_label)

        title = QLabel("Гайд по использованию")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #4a90e2; margin-top: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title)

        content = MathTextEdit()
        content.setPlainText(GUIDE_TEXT)
        card_layout.addWidget(content)

        layout.addWidget(card)
        self.setLayout(layout)


class SettingsPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(25, 25, 25, 25)

        back_btn = BackButton()
        back_btn.clicked.connect(lambda: self.app.navigate_to("main"))
        layout.addWidget(back_btn)

        title = QLabel("⚙️ Настройки")
        title.setStyleSheet("font-size: 28px; font-weight: bold; margin-top: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addSpacing(20)

        # Тема оформления
        theme_frame = QFrame()
        theme_frame.setStyleSheet("background-color: white; border-radius: 20px; padding: 20px;")
        theme_layout = QVBoxLayout(theme_frame)

        theme_title = QLabel("🎨 Тема оформления")
        theme_title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        theme_layout.addWidget(theme_title)

        # Кнопки выбора темы
        theme_buttons = QHBoxLayout()
        theme_buttons.setSpacing(15)

        light_btn = QPushButton("☀️ Светлая")
        light_btn.setStyleSheet("""
            QPushButton {
                background-color: #f0f2f5;
                color: #1a202c;
                border-radius: 25px;
                padding: 10px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #e2e8f0; }
        """)
        light_btn.clicked.connect(lambda: self.change_theme("light"))

        dark_btn = QPushButton("🌙 Тёмная")
        dark_btn.setStyleSheet("""
            QPushButton {
                background-color: #1e293b;
                color: #e2e8f0;
                border-radius: 25px;
                padding: 10px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #334155; }
        """)
        dark_btn.clicked.connect(lambda: self.change_theme("dark"))

        system_btn = QPushButton("💻 Системная")
        system_btn.setStyleSheet("""
            QPushButton {
                background-color: #24283b;
                color: #c0caf5;
                border-radius: 25px;
                padding: 10px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #3b4261; }
        """)
        system_btn.clicked.connect(lambda: self.change_theme("system"))

        theme_buttons.addWidget(light_btn)
        theme_buttons.addWidget(dark_btn)
        theme_buttons.addWidget(system_btn)

        theme_layout.addLayout(theme_buttons)
        layout.addWidget(theme_frame)

        # Информация
        info_frame = QFrame()
        info_frame.setStyleSheet("background-color: white; border-radius: 20px; padding: 20px;")
        info_layout = QVBoxLayout(info_frame)

        info_title = QLabel("ℹ️ О приложении")
        info_title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        info_layout.addWidget(info_title)

        info_text = QLabel(f"""
        ЕГЭ+ Версия {VERSION}

        Разработчик: Образовательная платформа
        Лицензия: Freeware

        Приложение для подготовки к ЕГЭ 
        и изучения высшей математики.
        """)
        info_text.setWordWrap(True)
        info_text.setStyleSheet("color: #666; line-height: 1.5;")
        info_layout.addWidget(info_text)

        layout.addWidget(info_frame)

        layout.addStretch()
        self.setLayout(layout)

    def change_theme(self, theme):
        self.app.theme = theme
        self.app.apply_theme()


# ==================== ГЛАВНОЕ ПРИЛОЖЕНИЕ ====================

class MobileMathApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЕГЭ+ | Современное обучение математике")
        self.setGeometry(100, 100, 450, 800)
        self.setMinimumSize(400, 650)

        User.load_users()

        self.central_widget = QWidget()
        self.central_widget.setStyleSheet("""
            QWidget {
                background-color: #f5f7fa;
                border-radius: 20px;
            }
        """)
        self.setCentralWidget(self.central_widget)

        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        self.stacked_widget = QStackedWidget()
        self.main_layout.addWidget(self.stacked_widget)

        # Страницы
        self.main_menu = MainMenuPage(self)
        self.eg_page = EGPage(self)
        self.higher_main_page = HigherMainPage(self)
        self.mathan_page = MathAnalysisPage(self)
        self.analyt_page = AnalyticGeometryPage(self)
        self.theory_page = TheoryPage(self)
        self.practice_page = PracticePage(self)
        self.task_page = TaskPage(self)
        self.task_display_page = TaskDisplayPage(self)
        self.guide_page = GuidePage(self)
        self.settings_page = SettingsPage(self)

        self.stacked_widget.addWidget(self.main_menu)
        self.stacked_widget.addWidget(self.eg_page)
        self.stacked_widget.addWidget(self.higher_main_page)
        self.stacked_widget.addWidget(self.mathan_page)
        self.stacked_widget.addWidget(self.analyt_page)
        self.stacked_widget.addWidget(self.theory_page)
        self.stacked_widget.addWidget(self.practice_page)
        self.stacked_widget.addWidget(self.task_page)
        self.stacked_widget.addWidget(self.task_display_page)
        self.stacked_widget.addWidget(self.guide_page)
        self.stacked_widget.addWidget(self.settings_page)

        self.stacked_widget.setCurrentWidget(self.main_menu)

        self.theme = "light"
        self.apply_theme()

    def apply_theme(self):
        if self.theme == "light":
            self.central_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: #f5f7fa;
                    border-radius: 20px;
                }}
                {LIGHT_STYLE}
            """)
        elif self.theme == "dark":
            self.central_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: #0f172a;
                    border-radius: 20px;
                }}
                {DARK_STYLE}
            """)
        else:
            self.central_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: #1a1b26;
                    border-radius: 20px;
                }}
                {SYSTEM_STYLE}
            """)

    def navigate_to(self, page_name):
        pages = {
            "main": self.main_menu,
            "eg": self.eg_page,
            "higher_main": self.higher_main_page,
            "mathan": self.mathan_page,
            "analyt": self.analyt_page,
            "theory": self.theory_page,
            "practice": self.practice_page,
            "task": self.task_page,
            "task_display": self.task_display_page,
            "guide": self.guide_page,
            "settings": self.settings_page
        }
        if page_name in pages:
            self.stacked_widget.setCurrentWidget(pages[page_name])

    def show_higher_theory(self, subsection):
        if subsection == "mathan":
            self.theory_page.set_content("📈 Математический анализ", MATHAN_THEORY)
        else:
            self.theory_page.set_content("📐 Аналитическая геометрия", ANALYT_THEORY)
        self.navigate_to("theory")

    def show_higher_practice(self, subsection):
        if subsection == "mathan":
            self.practice_page.set_practice(HIGHER_PRACTICE["mathan"], "📈 Математический анализ")
        else:
            self.practice_page.set_practice(HIGHER_PRACTICE["analyt"], "📐 Аналитическая геометрия")
        self.navigate_to("practice")

    def show_task(self, task_text):
        self.task_page.set_task(task_text)
        self.navigate_to("task")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MobileMathApp()
    window.show()
    sys.exit(app.exec())