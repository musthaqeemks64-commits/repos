import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="product")
mycursor=mydb.cursor()
sql="INSERT INTO orders(order_id,customer_id,order_amount)VALUES(%s,%s,%s)"
val3=("101","1","250")
val4=("102","2","150")
val5=("103","1","300")
mycursor.execute(sql,val3)
mycursor.execute(sql,val4)
mycursor.execute(sql,val5)
mydb.commit()
print(mycursor.rowcount,"Record Inserted.")
