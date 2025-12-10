import pymysql
import pyodbc
import messages
global db
db=pyodbc.connect("Driver={SQL Server Native Client 11.0};"
                      "Server=DESKTOP-A3AB9JP\VE_SERVER;"
                      "Database=pharm;"
                      "Trusted_Connection=yes;")

def select_one_row(sqlStr):
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    cursor = db.cursor()
    cursor.execute(sqlStr)
    res = cursor.fetchone()
    return res

def insert_one_row(sqlStr):
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    db = pyodbc.connect("Driver={SQL Server Native Client 11.0};"
                        "Server=DESKTOP-A3AB9JP\VE_SERVER;"
                        "Database=pharm;"
                        "Trusted_Connection=yes;")
    cursor1 = db.cursor()
    try:
        cursor1.execute(sqlStr)
        db.commit()
        db.close()
        messages.success()
    except:
        db.rollback()
        db.close()
        messages.failed()
def update_one_row(sqlStr):
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    cursor1 = db.cursor()
    try:
        cursor1.execute(sqlStr)
        db.commit()
        db.close()
        messages.success()
    except:
        db.rollback()
        db.close()
        messages.failed()

def select_all():
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    sql1 = """ SELECT * from clients  
                ORDER BY clients.firstname ASC"""
    cursor = db.cursor()
    cursor.execute(sql1)
    res = cursor.fetchall()
    return res

def select_all_1():
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    sql1 = """ SELECT depit as 'المبلغ',phone as 'التليفون',address as 'العنوان', lastname as 'الاسم الاخير',firstname as 'الاسم الاول'  from clients                   
                ORDER BY clients.depit DESC"""
    cursor = db.cursor()
    cursor.execute(sql1)
    res = cursor.fetchall()
    return res

def select_some_rows(sqlStr):
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    cursor = db.cursor()
    cursor.execute(sqlStr)
    res = cursor.fetchall()
    return res

def update_one_row(sqlStr):
    # db = pymysql.connect("localhost", 'root', '', 'pharm')
    cursor = db.cursor()
    try:
        cursor1 = db.cursor()
        cursor1.execute(sqlStr)
        db.commit()
        db.close()
        messages.success()
    except:
        db.rollback()
        db.close()
        messages.failed()

#
# import pandas as pd
# sql1 = """ SELECT withdraw.date,withdraw.value
#                                 FROM withdraw
#                                 WHERE withdraw.client_id=1 """
# sql2 = """ SELECT pay.date,pay.value
#                                 FROM pay
#                                 WHERE pay.client_id=1 """
# db = pymysql.connect("localhost", 'root', '', 'pharm')
# df1 = pd.read_sql(sql1, db)
# df1['النوع']='سحب'
# df2=pd.read_sql(sql2,db)
# df2['النوع']='دفع'
# df=df1.append(df2)
# df=df.sort_values(by='date' , ascending=True)
# print(df)