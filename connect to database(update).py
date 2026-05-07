import mysql.connector as sql
import  pandas as pd

db_connection=sql.connect(host='localhost',database='alluniversity',user='root',password='')
db_cursor=db_connection.cursor()

db_cursor.execute("update emp set sal=sal+5000 where ecode='E001' ")
db_connection.commit()
print(db_cursor.rowcount,"record updated.")

ch=pd.read_sql('SELECT * FROM emp', con=db_connection)
print(ch)
