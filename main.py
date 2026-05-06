import sys
from PyQt6.QtWidgets import QApplication
from ui import MobileMathApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    window = MobileMathApp()
    window.show()

    sys.exit(app.exec())