# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file '.\withdraw.ui'
#
# Created by: PyQt5 UI code generator 5.14.1
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(406, 369)
        Form.setStyleSheet("font: 16pt \"Arial\";")
        self.lineEdit = QtWidgets.QLineEdit(Form)
        self.lineEdit.setGeometry(QtCore.QRect(12, 30, 381, 31))
        self.lineEdit.setObjectName("lineEdit")
        self.doubleSpinBox = QtWidgets.QDoubleSpinBox(Form)
        self.doubleSpinBox.setGeometry(QtCore.QRect(20, 160, 181, 41))
        self.doubleSpinBox.setMaximum(99999.99)
        self.doubleSpinBox.setObjectName("doubleSpinBox")
        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(256, 160, 111, 41))
        self.label.setObjectName("label")
        self.doubleSpinBox_2 = QtWidgets.QDoubleSpinBox(Form)
        self.doubleSpinBox_2.setGeometry(QtCore.QRect(20, 240, 181, 41))
        self.doubleSpinBox_2.setMaximum(999999.99)
        self.doubleSpinBox_2.setObjectName("doubleSpinBox_2")
        self.label_2 = QtWidgets.QLabel(Form)
        self.label_2.setGeometry(QtCore.QRect(270, 240, 101, 41))
        self.label_2.setObjectName("label_2")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form)
        self.lineEdit_2.setGeometry(QtCore.QRect(20, 90, 181, 41))
        self.lineEdit_2.setReadOnly(True)
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label_3 = QtWidgets.QLabel(Form)
        self.label_3.setGeometry(QtCore.QRect(270, 90, 101, 41))
        self.label_3.setObjectName("label_3")
        self.pushButton = QtWidgets.QPushButton(Form)
        self.pushButton.setGeometry(QtCore.QRect(130, 310, 131, 41))
        self.pushButton.setObjectName("pushButton")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "سحب(صيدلية د/ محمد اسماعيل)"))
        self.lineEdit.setPlaceholderText(_translate("Form", "العميل.................."))
        self.label.setText(_translate("Form", "الفاتورة :"))
        self.label_2.setText(_translate("Form", "المدفوع :"))
        self.label_3.setText(_translate("Form", "الكلي :"))
        self.pushButton.setText(_translate("Form", "تأكيد"))
