from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import time
from datetime import datetime,date
import sys
import pymysql
import xlsxwriter
import pandas as pd
import messages
import mydb
from per import Ui_Form
class Period(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(Period, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.selctClient()
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.lineEdit.editingFinished.connect(self.doSomeThing)
        self.pushButton.clicked.connect(self.save)
        self.pushButton_2.clicked.connect(self.query)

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
            value = float(res[0])
            self.lineEdit_2.setText(str(value))
        except:
            self.lineEdit_2.setText(str(0))
    def query(self):
        if self.lineEdit.text()=='':
            messages.alert()
        else:
            end = self.dateEdit_2.date().toPyDate()
            start = self.dateEdit_3.date().toPyDate()
            id = int(self.lineEdit.text().split('-')[1])
            sql1 = """ SELECT withdraw.date,withdraw.value
                                    FROM withdraw
                                    WHERE withdraw.client_id= {} 
                                    and withdraw.date between '{}'and '{}' """.format(id,start,end)
            res = mydb.select_some_rows(sql1)
            if len(res) > 0:
                self.tableWidget.setColumnCount(2)
                self.tableWidget.setHorizontalHeaderLabels(
                    ['التاريخ', ' المبلغ'])
                self.tableWidget.setRowCount(0)
                for row_number, row_data in enumerate(res):
                    self.tableWidget.insertRow(row_number)
                    for column_number, data in enumerate(row_data):
                        self.tableWidget.setItem(row_number, column_number, QTableWidgetItem(str(data)))

            else:
                messages.empty()
            sql2 = """ SELECT pay.date,pay.value
                                            FROM pay
                                            WHERE pay.client_id= {}
                                             and pay.date between '{}'and '{}'""".format(id,start,end)
            res2 = mydb.select_some_rows(sql2)
            if len(res2) > 0:
                self.tableWidget_2.setColumnCount(2)
                self.tableWidget_2.setHorizontalHeaderLabels(
                    ['التاريخ', ' المبلغ'])
                self.tableWidget_2.setRowCount(0)
                for row_number, row_data in enumerate(res2):
                    self.tableWidget_2.insertRow(row_number)
                    for column_number, data in enumerate(row_data):
                        self.tableWidget_2.setItem(row_number, column_number, QTableWidgetItem(str(data)))
            else:
                messages.empty()
    def save(self):
        name=str(self.lineEdit.text())
        if name=='':
            messages.alert()
        else:
            end = self.dateEdit_2.date().toPyDate()
            start = self.dateEdit_3.date().toPyDate()
            id = int(self.lineEdit.text().split('-')[1])
            sql1 = """ SELECT withdraw.date,withdraw.value
                                            FROM withdraw
                                            WHERE withdraw.client_id={} 
                                            and withdraw.date between '{}'and '{}' """.format(id,start,end)
            sql2 = """ SELECT pay.date,pay.value
                                            FROM pay
                                            WHERE pay.client_id={} 
                                            and pay.date between '{}'and '{}' """.format(id,start,end)
            db = pymysql.connect("localhost", 'root', '', 'pharm')
            df1 = pd.read_sql(sql1, db)
            df1['النوع'] = 'سحب'
            df2 = pd.read_sql(sql2, db)
            df2['النوع'] = 'دفع'
            df = df1.append(df2)
            df = df.sort_values(by='date', ascending=True)
            filename = QFileDialog.getSaveFileName(self, 'Save File', '', ".xlsx(*.xlsx)")[0]
            writer=pd.ExcelWriter(filename,engine='xlsxwriter',date_format='mmmm dd yyyy')
            df.to_excel(writer,sheet_name='sheet1')
            workbook = writer.book
            worksheet = writer.sheets['sheet1']
            format1 = workbook.add_format({'num_format': 'd-mmm-yy'})
            worksheet.set_column('B:B', None, format1)
            worksheet.set_column('B:C', 40)
            writer.save()



