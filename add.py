# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file '.\addclient.ui'
#
# Created by: PyQt5 UI code generator 5.14.1
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(500, 319)
        Form.setStyleSheet("font: 16pt \"Arial\";")
        self.lineEdit = QtWidgets.QLineEdit(Form)
        self.lineEdit.setGeometry(QtCore.QRect(260, 20, 211, 41))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form)
        self.lineEdit_2.setGeometry(QtCore.QRect(260, 110, 211, 41))
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.pushButton = QtWidgets.QPushButton(Form)
        self.pushButton.setGeometry(QtCore.QRect(140, 260, 211, 41))
        self.pushButton.setObjectName("pushButton")
        self.lineEdit_3 = QtWidgets.QLineEdit(Form)
        self.lineEdit_3.setGeometry(QtCore.QRect(30, 110, 211, 41))
        self.lineEdit_3.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.lineEdit_4 = QtWidgets.QLineEdit(Form)
        self.lineEdit_4.setGeometry(QtCore.QRect(30, 20, 211, 41))
        self.lineEdit_4.setObjectName("lineEdit_4")
        self.doubleSpinBox = QtWidgets.QDoubleSpinBox(Form)
        self.doubleSpinBox.setGeometry(QtCore.QRect(30, 180, 211, 41))
        self.doubleSpinBox.setMaximum(99999.99)
        self.doubleSpinBox.setObjectName("doubleSpinBox")
        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(286, 172, 181, 61))
        self.label.setObjectName("label")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)
        Form.setTabOrder(self.lineEdit, self.lineEdit_4)
        Form.setTabOrder(self.lineEdit_4, self.lineEdit_2)
        Form.setTabOrder(self.lineEdit_2, self.lineEdit_3)
        Form.setTabOrder(self.lineEdit_3, self.doubleSpinBox)
        Form.setTabOrder(self.doubleSpinBox, self.pushButton)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "اضافة عميل(صيدلية د/ محمد اسماعيل)"))
        self.lineEdit.setPlaceholderText(_translate("Form", "الاسم الاول"))
        self.lineEdit_2.setPlaceholderText(_translate("Form", "العنوان"))
        self.pushButton.setText(_translate("Form", "اضافة عميل"))
        self.lineEdit_3.setPlaceholderText(_translate("Form", "رقم الهاتف"))
        self.lineEdit_4.setPlaceholderText(_translate("Form", "الاسم الاخير "))
        self.label.setText(_translate("Form", "المبلغ :"))
