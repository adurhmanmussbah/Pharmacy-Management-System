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
from withdrawing import Ui_Form
class Withdraw(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(Withdraw, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.selctClient()
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.lineEdit.editingFinished.connect(self.doSomeThing)
        self.pushButton.clicked.connect(self.withdraw)
    def selctClient(self):
        res = mydb.select_all()
        model=QStringListModel()
        model.setStringList([str(str(data[1])+' '+str(data[2])+'-'+str(data[0])) for data in res])
        completer=QCompleter()
        completer.setModel(model)
        self.lineEdit.setCompleter(completer)

    def doSomeThing(self):
        try:
            id = int(self.lineEdit.text().split('-')[1])
            sql1 = """ SELECT depit FROM clients WHERE id= '{}' """.format(id)
            res = mydb.select_one_row(sql1)
            value=float(res[0])
            self.lineEdit_2.setText(str(value))
        except:
            self.lineEdit_2.setText(str(0))

    def withdraw(self):
        if self.lineEdit.text()=='':
            messages.alert()
        else:
            ts = time.time()
            date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
            timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
            id = int(self.lineEdit.text().split('-')[1])
            debt = float(self.doubleSpinBox.value())
            if debt==0:
                messages.alert()
            else:
                pay=float(self.doubleSpinBox_2.value())
                total=debt-pay
                sql="""INSERT INTO withdraw (client_id	,date,	value)
                                VALUES ('{}', '{}', '{}')""".format(id,date,total)
                sql1=""" UPDATE clients
                    SET depit = depit+{}
                    WHERE id='{}' """.format(total,id)
                mydb.insert_one_row(sql)
                mydb.update_one_row(sql1)
                self.doubleSpinBox.setValue(0.0)
                self.doubleSpinBox_2.setValue(0.0)
                self.lineEdit.clear()
                self.lineEdit_2.clear()
