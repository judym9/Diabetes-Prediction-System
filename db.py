import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="hospital",
    cursorclass=pymysql.cursors.DictCursor #كل صف بيرجع كـ dictionary
)
