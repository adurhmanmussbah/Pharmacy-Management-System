from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import sys
import pymysql
import messages
import mydb
from add import Ui_Form
class AddClient(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(AddClient, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.pushButton.clicked.connect(self.insertClient)

    def insertClient(self):
        fname=self.lineEdit.text().strip()
        lname = self.lineEdit_4.text().strip()
        addres = self.lineEdit_2.text().strip()
        phone = self.lineEdit_3.text().strip()
        debt = self.doubleSpinBox.value()
        if fname=='' or lname=='' or addres=='' or phone=='':
            messages.alert()

        else:
            sql = """INSERT INTO clients (firstname	,lastname,	address,	phone,depit)
                            VALUES ('{}', '{}', '{}','{}','{}')""".format(fname, lname, addres,phone,debt)
            mydb.insert_one_row(sql)
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            self.lineEdit_4.clear()
            self.doubleSpinBox.setValue(0.0)
