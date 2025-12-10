from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import sys

def login_error():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Warning)
    msg.setText("authentication error")
    msg.setInformativeText("username and password do not match ")
    msg.setWindowTitle("authentication error")
    msg.exec_()

def success():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)
    msg.setText("عملية ناجحة")
    msg.setInformativeText("تمت العملة بنجاح")
    msg.setWindowTitle("done")
    retval = msg.exec_()
def failed():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Warning)
    msg.setText("عملية غير مكتمله")
    msg.setInformativeText("عملية غير مكتملة الرجاء المحاولة مرة اخري  ")
    msg.setWindowTitle("invalid process")
    retval = msg.exec_()
def alert():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Warning)
    msg.setText("بيانات غير صحيحة")
    msg.setInformativeText("من فضلك تأكد من صحة البيانات وأدخل البيانات الالزاميه")
    msg.setWindowTitle("invalid data")
    retval = msg.exec_()
def empty():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Warning)
    msg.setText("قاعدة البيانات فارغه")
    msg.setInformativeText("لم يتم الحصول علي نتائج  ")
    msg.setWindowTitle("empty report")
    retval = msg.exec_()