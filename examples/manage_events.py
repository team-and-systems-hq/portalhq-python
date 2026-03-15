"""Demonstrates event management operations.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import NotFoundError, PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)

try:
    # List events
    print("=== Events (first 10) ===")
    for i, event in enumerate(client.events.list()):
        print(f"  {event.get('name', 'N/A')} -- {event.get('start_date', 'N/A')}")
        if i >= 9:
            break

    # List event categories
    print("\n=== Event Categories ===")
    for cat in client.events.list_categories():
        print(f"  {cat.get('name', 'N/A')}")

    # List event locations
    print("\n=== Event Locations ===")
    for loc in client.events.list_locations():
        print(f"  {loc.get('name', 'N/A')}")

    # Demonstrate error handling
    print("\n=== Error Handling ===")
    try:
        client.events.get("00000000-0000-0000-0000-000000000000")
    except NotFoundError as e:
        print(f"  Caught expected error: {e}")

except PortalHQError as e:
    print(f"API error: {e}")
