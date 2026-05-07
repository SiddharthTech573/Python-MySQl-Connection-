import mysql.connector as sql
import  pandas as pd

db_connection=sql.connect(host='localhost',database='alluniversity',user='root',password='')
db_cursor=db_connection.cursor()

db_cursor.execute("delete from emp where ecode='E006' ")
db_connection.commit()
print(db_cursor.rowcount,"delete record.")

ch=pd.read_sql('SELECT * FROM emp', con=db_connection)
print(ch)
