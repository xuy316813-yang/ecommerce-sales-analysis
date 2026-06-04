import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="Xfy2004",
    database="ecommerce_analysis"
)

print("数据库连接成功")

conn.close()