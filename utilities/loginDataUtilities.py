import os

from utilities.jsonUtilities import JsonUtilities


class LoginDataUtilities:
    """Build login datasets from non-secret usernames and environment credentials."""

    @staticmethod
    def get_user(username=None):
        password = os.getenv("TEST_PASSWORD")
        if not password:
            raise RuntimeError(
                "TEST_PASSWORD is missing. Add it to your local .env file "
                "or configure it as a CI secret."
            )

        users = []
        data = JsonUtilities.read_json("login_data.json")
        for user in data["login_users"]:
            if username is None or user["username"] == username:
                users.append((user["username"], password))
        return users
