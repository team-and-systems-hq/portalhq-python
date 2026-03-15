"""Demonstrates pagination by iterating through all members.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)

try:
    # The PaginatedIterator lazily fetches pages as you iterate
    count = 0
    for member in client.members.list():
        count += 1
        if count <= 10:
            print(f"  [{count}] {member.get('first_name', '')} {member.get('last_name', '')}")

    print(f"\nTotal members iterated: {count}")

    # You can also pass query parameters for filtering
    print("\n=== Students (first 5) ===")
    for i, student in enumerate(client.members.list_students()):
        print(f"  {student.get('first_name', '')} {student.get('last_name', '')}")
        if i >= 4:
            break
except PortalHQError as e:
    print(f"API error: {e}")
