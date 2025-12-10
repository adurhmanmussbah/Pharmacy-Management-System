from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import sys
# import pymysql
import pyodbc
import mydb
import messages
from main import *
from log import Ui_Dialog
class Login(QWidget,Ui_Dialog):
    def __init__(self,parent=None):
        super(Login, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.pushButton.clicked.connect(self.login)
    def login(self):
        user = self.lineEdit.text()
        password = self.lineEdit_2.text()
        # db = pymysql.connect("localhost", 'root', '', 'pharm')
        db=pyodbc.connect("Driver={SQL Server Native Client 11.0};"
                      "Server=DESKTOP-A3AB9JP\VE_SERVER;"
                      "Database=pharm;"
                      "Trusted_Connection=yes;")
        cursor = db.cursor()
        sql = """ select * from users where username='{}' and password='{}' """.format(user, password)
        cursor.execute(sql)
        res = cursor.fetchall()
        if len(res)>0:
            self.main_obj = MainApp()
            self.hide()
            self.main_obj.show()
            self.main_obj.statusBar().showMessage('created by Abdurhman Mussbah                                    contact me  01016123715')
        else:
            messages.login_error()
def main():
    app=QApplication(sys.argv)
    window=Login()
    # app.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
    window.show()
    app.exec_()
main()