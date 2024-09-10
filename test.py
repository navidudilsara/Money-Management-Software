import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

class TestApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Cursor Test")
        self.setGeometry(100, 100, 300, 200)

        # Create a button
        self.button = QPushButton("Hover over me!", self)

        # Set up the layout
        layout = QVBoxLayout()
        layout.addWidget(self.button)
        self.setLayout(layout)

        # Load the QSS stylesheet
        self.load_stylesheet()

    def load_stylesheet(self):
        with open("test.qss", "r") as file:
            stylesheet = file.read()
            self.setStyleSheet(stylesheet)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TestApp()
    window.show()
    sys.exit(app.exec_())
