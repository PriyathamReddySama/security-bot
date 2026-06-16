
user_input = input("Enter username: ")

query = "SELECT * FROM users WHERE username=%s"

params = (user_input,)

print(query)
print(params)
