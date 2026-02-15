import pymysql

host = "localhost"
duser = 'root'
dname = 'SMPP'
dpassword = 'Swamy@1234'

def get_connection():
    return pymysql.connect(
        host=host, user=duser, password=dpassword, db=dname,
        cursorclass=pymysql.cursors.DictCursor
    )