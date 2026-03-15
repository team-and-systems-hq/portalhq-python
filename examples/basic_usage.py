"""Basic usage of the PortalHQ Python SDK.

Reads credentials from a .env file or environment variables.
Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    print("Set PORTALHQ_URL and PORTALHQ_TOKEN in a .env file or as environment variables.")
    raise SystemExit(1)

try:
    # List all campuses
    print("=== Campuses ===")
    for campus in client.campuses.list():
        print(f"  {campus.get('name', 'N/A')} (id={campus.get('id', 'N/A')})")

    # List first 5 members
    print("\n=== Members (first 5) ===")
    for i, member in enumerate(client.members.list()):
        print(f"  {member.get('first_name', '')} {member.get('last_name', '')} ({member.get('email', '')})")
        if i >= 4:
            break
except PortalHQError as e:
    print(f"API error: {e}")

print("\nDone.")
