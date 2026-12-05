import os


class LoginDataUtilities:
    """Load login usernames and password from environment variables only."""

    @staticmethod
    def get_user(username=None):
        configured_users = os.getenv("TEST_USERNAMES", "").strip()
        if configured_users:
            usernames = [value.strip() for value in configured_users.split(",") if value.strip()]
        else:
            single_user = os.getenv("TEST_USERNAME", "").strip()
            usernames = [single_user] if single_user else []

        if username:
            usernames = [value for value in usernames if value == username]

        password = os.getenv("TEST_PASSWORD")
        if not usernames:
            raise RuntimeError(
                "No login username configured. Set TEST_USERNAME or TEST_USERNAMES "
                "in .env or GitHub Actions secrets."
            )
        if not password:
            raise RuntimeError(
                "TEST_PASSWORD is missing. Set it in .env or GitHub Actions secrets."
            )

        return [(value, password) for value in usernames]
