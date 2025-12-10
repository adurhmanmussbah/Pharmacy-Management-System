from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.uic import loadUiType
from os import path
import sys
import pymysql
from addclient import *
from withdraw import *
from pay import *
from browse import *
from hist import *
from period import *
from updateclient import *
from search import *
from index import Ui_MainWindow
class MainApp(QMainWindow,Ui_MainWindow):
    def __init__(self,parent=None):
        super(MainApp, self).__init__(parent)
        QMainWindow.__init__(self)
        self.setupUi(self)
        self.Handle_Ui()
        self.Handle_Buttons()
    def Handle_Ui(self):
        self.mdiArea.cascadeSubWindows()


    def Handle_Ui(self):
        self.setWindowIcon(QIcon('images.png'))
    def Handle_Buttons(self):
        self.action.triggered.connect(self.openAddClient)
        self.pushButton.clicked.connect(self.openAddClient)
        self.action_3.triggered.connect(self.openbrowse)
        self.pushButton_3.clicked.connect(self.openbrowse)
        self.action_5.triggered.connect(self.openwithdraw)
        self.pushButton_4.clicked.connect(self.openwithdraw)
        self.action_6.triggered.connect(self.openpay)
        self.pushButton_5.clicked.connect(self.openpay)
        self.action_8.triggered.connect(self.openhist)
        self.pushButton_6.clicked.connect(self.openhist)
        self.action_11.triggered.connect(self.openperiod)
        self.pushButton_8.clicked.connect(self.openperiod)
        self.action_10.triggered.connect(self.openupdate)
        self.pushButton_2.clicked.connect(self.openupdate)
        self.action_12.triggered.connect(self.openSearch)
        self.pushButton_7.clicked.connect(self.openSearch)
    def openAddClient(self):
        addClient=AddClient()
        sub=QMdiSubWindow()
        sub.setWidget(addClient)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(530, 350)
        s.setMaximumSize(530,350)
        addClient.show()

    def openSearch(self):
        search=Search()
        sub=QMdiSubWindow()
        sub.setWidget(search)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(550, 410)
        s.setMaximumSize(550,410)
        search.show()
    def openwithdraw(self):
        withdraw=Withdraw()
        sub=QMdiSubWindow()
        sub.setWidget(withdraw)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(430, 400)
        s.setMaximumSize(430,400)
        withdraw.show()
    def openpay(self):
        pay=Pay()
        sub=QMdiSubWindow()
        sub.setWidget(pay)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(430, 360)
        s.setMaximumSize(430,360)
        pay.show()

    def openbrowse(self):
        browse=BrowseClient()
        sub=QMdiSubWindow()
        sub.setWidget(browse)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(910, 620)
        s.setMaximumSize(910,620)
        browse.show()

    def openhist(self):
        hist=Hist()
        sub=QMdiSubWindow()
        sub.setWidget(hist)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(815, 370)
        s.setMaximumSize(815,370)
        hist.show()

    def openperiod(self):
        period=Period()
        sub=QMdiSubWindow()
        sub.setWidget(period)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(905, 500)
        s.setMaximumSize(905,500)
        period.show()

    def openupdate(self):
        update=UpdateClient()
        sub=QMdiSubWindow()
        sub.setWidget(update)
        s=self.mdiArea.addSubWindow(sub)
        s.setMinimumSize(700, 440)
        s.setMaximumSize(700,440)
        update.show()

