
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import time
import datetime
import sys
import pymysql
import messages
import mydb
from update import Ui_Form
class UpdateClient(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(UpdateClient, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.selctClient()
        # self.setFixedSize(483,350)
        # self.setWindowTitle('Sign up OMR System')
        self.setWindowIcon(QIcon('images.png'))

    def Handle_Buttons(self):
        self.pushButton.clicked.connect(self.updateClient)
        self.pushButton_2.clicked.connect(self.deleteClient)
        self.lineEdit.editingFinished.connect(self.doSomeThing)

    def selctClient(self):
        res = mydb.select_all()
        model = QStringListModel()
        model.setStringList([str(str(data[1]) + ' ' + str(data[2]) + '-' + str(data[0])) for data in res])
        completer = QCompleter()
        completer.setModel(model)
        self.lineEdit.setCompleter(completer)

    def doSomeThing(self):
        try:
            id = int(self.lineEdit.text().split('-')[1])
            sql1 = """ SELECT * FROM clients WHERE id= '{}' """.format(id)
            res = mydb.select_one_row(sql1)
            self.lineEdit_2.setText(str(res[1]))
            self.lineEdit_6.setText(str(res[2]))
            self.lineEdit_3.setText(str(res[3]))
            self.lineEdit_7.setText(str(res[4]))
            self.doubleSpinBox.setValue(float(res[5]))

        except:
            self.lineEdit_2.setText('....')
            self.lineEdit_6.setText('....')
            self.lineEdit_3.setText('....')
            self.lineEdit_7.setText('....')
            self.doubleSpinBox.setValue(0.0)

    def updateClient(self):
        if self.lineEdit.text()=='':
            messages.alert()
        else:
            id = int(self.lineEdit.text().split('-')[1])
            fname = self.lineEdit_2.text().strip()
            lname = self.lineEdit_6.text().strip()
            addres = self.lineEdit_3.text().strip()
            phone = self.lineEdit_7.text().strip()
            debt = self.doubleSpinBox.value()
            if fname == '' or lname == '' or addres == '' or phone == '':
                messages.alert()
            else:
                sql = """ UPDATE clients 
                        set address='{}',phone= '{}',firstname= '{}',lastname='{}',depit='{}'
                        where id={}""".format(addres, phone, fname, lname, debt, id)
                mydb.update_one_row(sql)
                self.lineEdit.clear()
                self.lineEdit_2.clear()
                self.lineEdit_6.clear()
                self.lineEdit_3.clear()
                self.lineEdit_7.clear()
    def deleteClient(self):
        if self.lineEdit.text()=='':
            messages.alert()
        else:
            id = int(self.lineEdit.text().split('-')[1])
            db = mydb.db
            cursor = db.cursor()
            sql = """  DELETE FROM pay where client_id={}""".format(id)
            sql1="""  DELETE FROM withdraw where client_id={}""".format(id)
            sql2 = """  DELETE FROM clients where id={}""".format(id)
            try:
                cursor.execute(sql)
                cursor.execute(sql1)
                cursor.execute(sql2)
                db.commit()
                db.close()
                messages.success()
            except:
                db.rollback()
                db.close()
                messages.failed()