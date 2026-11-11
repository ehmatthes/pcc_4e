users = {
    "aeinstein": {
        "email": "albert_einstein@example.com",
        "location": "princeton",
        "field": "physics",
    },
    "mcurie": {
        "email": "marie_curie@example.com",
        "location": "paris",
        "field": "chemistry",
    },
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")

    print(f"\tEmail: {user_info['email']}")
    print(f"\tLocation: {user_info['location'].title()}")
    print(f"\tField: {user_info['field'].title()}")
