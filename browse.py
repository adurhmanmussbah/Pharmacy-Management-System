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
import pandas as pd
import xlsxwriter
from browseclient import Ui_Form
class BrowseClient(QWidget,Ui_Form):
    def __init__(self,parent=None):
        super(BrowseClient, self).__init__(parent)
        QWidget.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.selctClient()
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.pushButton.clicked.connect(self.save)

    def selctClient(self):
        res = mydb.select_all_1()
        if len(res) > 0:
            self.tableWidget.setColumnCount(5)
            self.tableWidget.setHorizontalHeaderLabels([' المبلغ',' الهاتف','العنوان','الاسم الاخير ',' الاسم الاول'])
            self.tableWidget.setRowCount(0)
            for row_number, row_data in enumerate(res):
                self.tableWidget.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    self.tableWidget.setItem(row_number, column_number, QTableWidgetItem(str(data)))

        else:
            messages.empty()

    def save(self):
        sql1 = """ SELECT depit as 'المبلغ',phone as 'التليفون',address as 'العنوان', lastname as 'الاسم الاخير',firstname as 'الاسم الاول'  from clients"""
        db = mydb.db
        df1 = pd.read_sql(sql1, db)
        filename = QFileDialog.getSaveFileName(self, 'Save File', '', ".xlsx(*.xlsx)")[0]
        writer=pd.ExcelWriter(filename,engine='xlsxwriter',date_format='mmmm dd yyyy')
        df1.to_excel(writer,sheet_name='sheet1')
        workbook = writer.book
        worksheet = writer.sheets['sheet1']
        format1 = workbook.add_format({'num_format': ''})
        worksheet.set_column('E:E', None, format1)
        worksheet.set_column('B:C', 40)
        writer.save()