def query_user(username):
    sql = "SELECT * FROM user WHERE name = '" + username + "'"
    print(sql)
    return sql

if __name__ == "__main__":
    user_input = input("enter username: ")
    query_user(user_input)
