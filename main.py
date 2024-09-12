import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QRadioButton, QComboBox, QTextEdit, QPushButton, QVBoxLayout, QHBoxLayout, QSizePolicy
from PyQt5.QtCore import Qt, QRegExp
from PyQt5.QtGui import QFont, QFontDatabase, QIntValidator, QRegExpValidator

class MoneyManagementApp(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Money Manager")


        # Pin-to-top this window
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)


        # Creating the layout grid
        layout = QVBoxLayout()
        h1_layout = QHBoxLayout()
        h2_layout = QHBoxLayout()
        h3_layout = QHBoxLayout()

        # Creating Amount, Date, Time enter fields
        self.amount_label = QLabel("Amount(Rs):")
        self.amount_field = QLineEdit()
        amount = self.amount_field.text()
        self.amount_field.setValidator(QIntValidator(self))

        self.date_label = QLabel("Date <i>(yyyy/mm/dd)</i>:")
        self.date_field = QLineEdit()
        date = self.date_field.text()
        self.date_field.setInputMask("0000/00/00;_")

        self.time_label = QLabel("Time <i>(hh/mm)</i>:")
        self.time_field = QLineEdit()
        time = self.time_field.text()
        self.time_field.setInputMask("00:00;_")

        self.ampm_combo = QComboBox()
        self.ampm_combo.addItems(["AM", "PM"])
        ampm = self.ampm_combo.currentText()

        # Adding Amount, Date, Time enter fields to horizontal line 1
        h1_layout.addWidget(self.amount_label)
        h1_layout.addWidget(self.amount_field)
        h1_layout.addWidget(self.date_label)
        h1_layout.addWidget(self.date_field)
        h1_layout.addWidget(self.time_label)
        h1_layout.addWidget(self.time_field)
        h1_layout.addWidget(self.ampm_combo)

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
        self.forgot_transaction.setFixedWidth(350)
        self.save_button = QPushButton("Save")
        self.save_button.setFixedSize(self.save_button.sizeHint())
        self.log = QLabel("Recent transactions:")
        self.transactions = QLabel()


        # Calling function to set object names for variables as their names
        self.set_object_names()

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
        layout.addWidget(self.transactions)


        self.setLayout(layout)

        self.save_button.clicked.connect(self.save_transaction)

        with open("style.qss", "r") as file:
            self.setStyleSheet(file.read())



    # Setting object names
    def set_object_names(self):
        self.amount_label.setObjectName("amount_label")
        self.amount_field.setObjectName("amount_field")
        self.date_label.setObjectName("date_label")
        self.date_field.setObjectName("date_field")
        self.time_label.setObjectName("time_label")
        self.time_field.setObjectName("time_field")
        self.ampm_combo.setObjectName("ampm_combo")
        self.paid_radio.setObjectName("paid_radio")
        self.receive_radio.setObjectName("receive_radio")
        self.description_label.setObjectName("description_label")
        self.description_field.setObjectName("description_field")
        self.forgot_transaction.setObjectName("forgot_transaction")
        self.save_button.setObjectName("save_button")
        self.log.setObjectName("log")



        # validity
        self.date_valid = False
        self.time_valid = False

    def time_validity(self):
        time_parts = self.time_field.text().split(":")
        hours = int(time_parts[0])
        minutes = int(time_parts[1])

        if 1 <= hours <= 12 and 00 <= minutes <= 59:
            self.time_valid = True

    def date_validity(self):
        date_parts = self.date_field.text().split("/")
        year = int(date_parts[0])
        month = int(date_parts[1])
        date = int(date_parts[2])

        if 1 <= month <= 12 and 1 <= date <= 31:
            self.date_valid = True





    # Function to be executed when save button is clicked
    def save_transaction(self):

        amount = self.amount_field.text()
        date = self.date_field.text()
        time = ""
        ampm = ""
        time_str = ""
        if self.time_field.text() != ":":
            self.time_validity()
            if self.time_valid:
                time = self.time_field.text()
                ampm = self.ampm_combo.currentText()
                time_str = f" at {time}{ampm}"
            else:
                pass
        
        self.date_validity()

        if self.date_valid:
            with open("log.txt", "a") as file:
                file.write(f"Rs.{amount} on {date}{time_str}\n")

                
        print(f"Amount: {amount}, Date: {date}, Time:{time}{ampm}")

        with open("log.txt", "r") as log:
            self.transaction_history = log.readlines()
        
        self.reversed_text = "".join(self.transaction_history[::-1])

        self.transactions.setText(self.reversed_text)

        self.amount_field.clear()
        self.date_field.clear()
        self.time_field.clear()
            

        


if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Setting font for the app
    rubik_path = "fonts/Rubik-Regular.ttf"
    rubik_id = QFontDatabase.addApplicationFont(rubik_path)
    font_families = QFontDatabase.applicationFontFamilies(rubik_id)
    if font_families:
        rubik = QFont(font_families[0], 10)
        app.setFont(rubik)    

    window = MoneyManagementApp()
    window.show()
    sys.exit(app.exec_())




