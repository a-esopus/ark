from flask import request
import sqlite3


def calc(a, b):
    if a == 1:
        if b == 2:
            if a + b > 3:
                print("big")
            else:
                print("small")
    # 除数为零风险
    return a / b

def get_user():
    # 不安全字符串拼接（注入风险）
    name = input("input name:")
    sql = "select * from user where name = '" + name + "'"
    print(sql)

if __name__ == "__main__":
    calc(1, 0)
    get_user()

def unsafe_query():
    user_input = request.args.get("name")
    sql = f"SELECT * FROM user WHERE name = '{user_input}'"
    conn = sqlite3.connect("test.db")
    conn.execute(sql)
