def build_profile(username, field, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info["username"] = username
    user_info["field"] = field
    return user_info

user_profile = build_profile("aeinstein", "physics",
        location="princeton", email="aeinstein@example.com")
print(user_profile)
