import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QRadioButton, QTextEdit, QPushButton, QVBoxLayout, QHBoxLayout

class MoneyManagementApp(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Money Manager")

        # Creating the layout grid
        layout = QVBoxLayout()
        h1_layout = QHBoxLayout()
        h2_layout = QHBoxLayout()
        h3_layout = QHBoxLayout()

        # Creating Amount, Date, Time enter fields
        self.amount_label = QLabel("Amount")
        self.amount_field = QLineEdit()
        self.date_label = QLabel("Date")
        self.date_field = QLineEdit()
        self.time_label = QLabel("Time")
        self.time_field = QLineEdit()

        # Adding Amount, Date, Time enter fields to horizontal line 1
        h1_layout.addWidget(self.amount_label)
        h1_layout.addWidget(self.amount_field)
        h1_layout.addWidget(self.date_label)
        h1_layout.addWidget(self.date_field)
        h1_layout.addWidget(self.time_label)
        h1_layout.addWidget(self.time_field)

        # Creating radio buttons to choose between the transaction modes(paid or received) and description box
        self.paid_radio = QRadioButton("Paid")
        self.receive_radio = QRadioButton("Received")
        self.description_label = QLabel("Description(optional)")
        self.description_field = QTextEdit()
        self.description_field.setPlaceholderText("max 100 characters")
        self.description_field.setFixedHeight(50)

        # Adding radio buttons to horizontal line 2
        h2_layout.addWidget(self.paid_radio)
        h2_layout.addWidget(self.receive_radio)
        h2_layout.addStretch()

        # Creating forgot_transaction button, save button, and transaction log
        self.forgot_transaction = QPushButton("Click here if you forgot your transaction")
        self.forgot_transaction.setFixedSize(self.forgot_transaction.sizeHint())
        self.save_button = QPushButton("Save")
        self.save_button.setFixedSize(self.save_button.sizeHint())
        self.log = QLabel("Log:")

        # Adding log to horizontal line 3
        h3_layout.addWidget(self.log)

        # Adding all 3 horizontal lines to main vertical line
        layout.addLayout(h1_layout)
        layout.addLayout(h2_layout)
        layout.addWidget(self.description_label)
        layout.addWidget(self.description_field)
        layout.addWidget(self.forgot_transaction)
        layout.addWidget(self.save_button)
        layout.addLayout(h3_layout)

        self.setLayout(layout)

        self.save_button.clicked.connect(self.save_transaction)

        # Function to be executed when save button is clicked
    def save_transaction(self):
        pass

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MoneyManagementApp()
    window.show()
    sys.exit(app.exec_())




