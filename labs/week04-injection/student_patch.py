
import ipaddress


def authenticate(connection, username: str, password: str):
    """Return the matching (id, username) row or None.

    Bind the two values as SQLite parameters.
    """
    cursor = connection.execute(
        """
        SELECT id, username
        FROM users
        WHERE username = ? AND password = ?
        """,
        (username, password)
    )

    return cursor.fetchone()


def ping_argv(host: str) -> list[str]:
    """Return ['ping', '-c', '1', host] for a single IPv4 address.

    Reject command separators, extra arguments, hostnames
    and invalid addresses with ValueError.
    """
    try:
        ipaddress.IPv4Address(host)
    except (ValueError, TypeError):
        raise ValueError("Invalid IPv4 address")

    return ["ping", "-c", "1", host]

