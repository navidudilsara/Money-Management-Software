import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QRadioButton, QTextEdit, QPushButton, QVBoxLayout, \
    QHBoxLayout


class MoneyManagerApp(QWidget):
    def __init__(self):
        super().__init__()

        # Set window title
        self.setWindowTitle('Money Manager')

        # Layouts
        layout = QVBoxLayout()  # Main vertical layout
        h_layout1 = QHBoxLayout()  # Horizontal layout for amount, date, time
        h_layout2 = QHBoxLayout()  # Horizontal layout for radio buttons (Paid, Received)
        h_layout3 = QHBoxLayout()  # For Log section

        # Create UI elements
        self.amount_label = QLabel('Amount:')
        self.amount_input = QLineEdit()
        self.date_label = QLabel('Date:')
        self.date_input = QLineEdit()
        self.time_label = QLabel('Time:')
        self.time_input = QLineEdit()

        self.paid_radio = QRadioButton('Paid')
        self.received_radio = QRadioButton('Received')

        self.description_label = QLabel('Description:')
        self.description_input = QTextEdit()
        self.description_input.setMaximumHeight(60)  # Limit the description box height
        self.description_input.setPlaceholderText('Optional (max 100 characters)')

        self.forgotten_button = QPushButton('Click here if you forgotten any transaction')

        self.save_button = QPushButton('Save Transaction')

        self.log_label = QLabel('Log:')

        # Add widgets to layout
        h_layout1.addWidget(self.amount_label)
        h_layout1.addWidget(self.amount_input)
        h_layout1.addWidget(self.date_label)
        h_layout1.addWidget(self.date_input)
        h_layout1.addWidget(self.time_label)
        h_layout1.addWidget(self.time_input)

        h_layout2.addWidget(self.paid_radio)
        h_layout2.addWidget(self.received_radio)

        h_layout3.addWidget(self.log_label)

        layout.addLayout(h_layout1)
        layout.addLayout(h_layout2)
        layout.addWidget(self.description_label)
        layout.addWidget(self.description_input)
        layout.addWidget(self.forgotten_button)
        layout.addWidget(self.save_button)
        layout.addLayout(h_layout3)

        self.setLayout(layout)

        # Signals
        self.save_button.clicked.connect(self.save_transaction)

    # Method to save transaction (will be completed later)
    def save_transaction(self):
        pass  # We'll write the actual saving logic in the next steps


# Main execution
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MoneyManagerApp()
    window.show()
    sys.exit(app.exec_())
