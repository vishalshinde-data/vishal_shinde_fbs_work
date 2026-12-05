import mysql.connector as c
print("I am in MYSQL")
con = c.connect(
    host = "localhost",
    user = "root",
    password ="Vishal@4321",
)
# if con.is_connector():
#     print("connection hoo gaya")
# else:
#     print("kuch to gadbad hai")

cur = con.cursor()
# cur.execute("create database ")
# cur.execute("create table emp1 (eid int,name varchar(20))")
cur.execute("create table emp1 (eid int,name varchar(20))")
q = "insert into emp(eid,name)values(%s','%s)"
value =(1, "Rahul"),(2,"Vishal")
cur.execute(q,value)

cur.executemany(q, value)
con.commit()
print(cur.rowcount)


q="select * from emp"
cur.execute(q)
d=cur.fetchone()
d=cur.fetchall()
for i in d:
    print(i)

