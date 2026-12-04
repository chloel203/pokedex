users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]
for users in users:
    try:
        if users["role"] =="admin":
            print (users)
    except KeyError:
        continue