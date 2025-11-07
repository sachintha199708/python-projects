import sys
from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,
                             QPushButton,QVBoxLayout,QHBoxLayout)
from PyQt5.QtCore import QTimer,QTime,Qt
import keyboard

class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.ans_label = QLabel("0",self)
        self.num1 = QPushButton("1",self)
        self.num2 = QPushButton("2", self)
        self.num3 = QPushButton("3", self)
        self.num4= QPushButton("4", self)
        self.num5 = QPushButton("5", self)
        self.num6 = QPushButton("6", self)
        self.num7 = QPushButton("7", self)
        self.num8 = QPushButton("8", self)
        self.num9 = QPushButton("9", self)
        self.num0 = QPushButton("0", self)
        self.add = QPushButton("+", self)
        self.sub = QPushButton("-", self)
        self.multi = QPushButton("*", self)
        self.div = QPushButton("/", self)
        self.deci = QPushButton(".", self)
        self.equal = QPushButton("=", self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Calculator")

        vbox =QVBoxLayout()
        vbox.addWidget(self.ans_label)

        self.setLayout(vbox)

        self.ans_label.setAlignment(Qt.AlignLeft)

        hbox1 = QHBoxLayout()

        hbox1.addWidget(self.num7)
        hbox1.addWidget(self.num8)
        hbox1.addWidget(self.num9)
        hbox1.addWidget(self.add)

        vbox.addLayout(hbox1)

        hbox2 = QHBoxLayout()

        hbox2.addWidget(self.num4)
        hbox2.addWidget(self.num5)
        hbox2.addWidget(self.num6)
        hbox2.addWidget(self.sub)

        vbox.addLayout(hbox2)

        hbox3 = QHBoxLayout()

        hbox3.addWidget(self.num1)
        hbox3.addWidget(self.num2)
        hbox3.addWidget(self.num3)
        hbox3.addWidget(self.multi)

        vbox.addLayout(hbox3)

        hbox4 = QHBoxLayout()

        hbox4.addWidget(self.num0)
        hbox4.addWidget(self.deci)
        hbox4.addWidget(self.div)
        hbox4.addWidget(self.equal)

        vbox.addLayout(hbox4)

        self.setStyleSheet("""
         QPushButton, QLabel{
         padding:20px 20px;
        font-weight :bold;
        font-family:calibri;
         }
                        QPushButton{
                                font-size:50px ;
                                    }
                                    QLabel{
                                    font-size:80px ;
                                    background-color: lightblue;
                                    border-radius:20px;
                                    }
                                  """)

    def on_key_press(self):
        if self.name == '1':
            print('1')
    keyboard.on_press(on_key_press)
    keyboard.wait('esc')





if __name__ =="__main__":
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec_())