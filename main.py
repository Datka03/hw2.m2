import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()  
        self.setWindowTitle("Окно с декомпозицией") 
        self.init_ui()  

    def init_ui(self):
        self.label = QLabel('Hello everyone!')  
        self.line = QLineEdit()                 
        self.button = QPushButton("Нажми меня") 
        self.button.clicked.connect(self.on_click)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.line)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def on_click(self):
        self.label.setText("Кнопка нажата!")

def main():
    app = QApplication(sys.argv)  
    window = MainWindow()         
    window.show()                 
    sys.exit(app.exec())          

if __name__ == "__main__":
    main()

