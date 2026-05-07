import mysql.connector as sql
import  pandas as pd

db_connection=sql.connect(host='localhost',database='alluniversity',user='root',password='')
db_cursor=db_connection.cursor()

db_cursor.execute("INSERT INTO emp(ecode,ename,sal,dcode) VALUES('E011','sharan',25000,'D011')")
db_connection.commit()
print(db_cursor.rowcount,"record inserted.")

ch=pd.read_sql('SELECT * FROM emp', con=db_connection)
print(ch)
