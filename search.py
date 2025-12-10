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

from searching import Ui_Form
class Search(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(Search, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.selctClient()
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.lineEdit.editingFinished.connect(self.doSomeThing)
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
            sql2 = """ SELECT sum(withdraw.value) 
                    FROM withdraw
                    WHERE withdraw.client_id='{}'
                    GROUP BY withdraw.client_id """.format(id)
            sql3 = """ SELECT sum(pay.value) 
                                FROM pay
                                WHERE pay.client_id='{}'
                                GROUP BY pay.client_id """.format(id)
            remain = mydb.select_one_row(sql1)
            withdraw= mydb.select_one_row(sql2)
            pay= mydb.select_one_row(sql3)
            if withdraw is not None:
                value1 = float(withdraw[0])
            else:
                value1=0
            if pay is not None:
                value2 = float(pay[0])
            else:
                value2=0
            value = float(remain[0])
            self.lineEdit_2.setText(str(value1))
            self.lineEdit_3.setText(str(value2))
            self.lineEdit_4.setText(str(value))
            old=value-(value1-value2)
            self.lineEdit_5.setText(str(old))
        except:
            self.lineEdit_2.setText(str(0))
            self.lineEdit_3.setText(str(0))
            self.lineEdit_4.setText(str(0))
            self.lineEdit_5.setText(str(0))


