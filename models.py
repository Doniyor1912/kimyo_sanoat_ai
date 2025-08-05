import psycopg2
from main import *


conn = psycopg2.connect(
    dbname="kimyo_test_db", user="postgres", password="1", host="192.168.5.129", port="5432"
)
cur = conn.cursor()

data = answer

cur.execute(data)
rows = cur.fetchall()

cur.close()
conn.close()
print(rows)



