import sqlite3
from sqlite3 import Error

global conn, cur

try:  
    conn = sqlite3.connect('uczen-klasa.db')
    cur = conn.cursor()
except Error as e:
    print(e)

def execute(sql,args):
    cur.execute(sql,args)
    conn.commit()

def add_class(cl):
    sql = "INSERT INTO Classes VALUES (NULL,?,?,?)"
    execute(sql, cl)
    print(f"Row with id - {cur.lastrowid} - has been added to Classes")

def add_student(st):
    sql = "INSERT INTO Students VALUES (NULL,?,?,?,?)"
    execute(sql, st)
    print(f"Row with id - {cur.lastrowid} - has been added to Students")

def select_all(table):
    cur.execute(f"SELECT * FROM {table}")
    rows = cur.fetchall()
    return rows

def select_where(table,**kwargs):
    keys = [(f'{k} = ?') for k in kwargs]
    q = ' AND '.join(keys)
    values = ()
    for v in kwargs.values():
        values += (v,)
    cur.execute(f'SELECT * FROM {table} WHERE {q}', values)
    return cur.fetchall()

def update(table,id,**kwargs):
    parameters = [f'{k} = ?' for k in kwargs]
    parameters = ', '.join(parameters)
    values = ()
    for v in kwargs.values():
        values += (v,)
    values += (id,)
    execute(f'UPDATE {table} SET {parameters} WHERE id = ?', values)
    print(f"Row with id - {id} - has been updated")

def delete(table,id):
    execute(f'DELETE FROM {table} WHERE id = {id}',())
    print(f"Row with id - {id} - has been deleted")


# add_class(('3B', 302, 2020))
# add_student(('Michał', 'Wiśniewski', '2005-09-09',4.0))
# print(select_all('Classes'))
# print(select_where('Students', id=2, surname='Nowak'))
# update('Students', 2, surname='Michniewicz')
# delete('Students',10)

conn.close()