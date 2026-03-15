"""Deep dive into the Events module — events, categories, types,
locations, occurrences, and approval workflows.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)

try:
    # ── Reference data ───────────────────────────────────────

    print("=== Event Categories ===")
    for c in client.events.list_categories():
        print(f"  {c.get('name')}")

    print("\n=== Event Types ===")
    for t in client.events.list_types():
        print(f"  {t.get('name')}")

    print("\n=== Event Locations (first 15) ===")
    for i, loc in enumerate(client.events.list_locations()):
        print(f"  {loc.get('name')}")
        if i >= 14:
            break

    print("\n=== Approval Groups ===")
    for g in client.events.list_approval_groups():
        print(f"  {g.get('name')}")

    # ── Events with full detail ──────────────────────────────

    print("\n=== Events (first 5 with detail) ===")
    for i, e in enumerate(client.events.list()):
        print(f"\n  [{i+1}] {e.get('title', 'N/A')}")
        print(f"      Type: {e.get('eventtype_name')}")
        print(f"      Start: {e.get('start')}  End: {e.get('end')}")
        print(f"      Location: {e.get('location')}")
        print(f"      All day: {e.get('all_day')}  Status: {e.get('status')}")
        print(f"      On website: {e.get('display_on_website')}")
        if e.get("cost"):
            print(f"      Cost: {e['cost']}  Per student: {e.get('cost_per_student')}")
        if e.get("staff_involved"):
            print(f"      Staff involved: {e['staff_involved']}")
        if i >= 4:
            break

    # ── Calendar occurrences for a date range ────────────────

    print("\n=== Event Occurrences (March 2026, first 10) ===")
    for i, occ in enumerate(client.events.list_occurrences(start="2026-03-01", end="2026-03-31")):
        print(f"  {occ.get('start', '')[:10]} | {occ['title']} | type={occ.get('event_type')} | all_day={occ.get('allDay')}")
        if i >= 9:
            break

except PortalHQError as e:
    print(f"\nAPI error: {e}")
