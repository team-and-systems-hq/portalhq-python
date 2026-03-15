"""Explore the Fixtures module — activities, teams, venues, sessions,
student enrolments, and attendance.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)

try:
    # ── Activities and categories ────────────────────────────

    print("=== Activity Categories ===")
    for cat in client.fixtures.list_activity_categories():
        print(f"  {cat['name']} (code={cat.get('code')})")

    print("\n=== Activities ===")
    for a in client.fixtures.list_activities():
        cat = a.get("activity_category")
        cat_name = cat.get("name", "") if isinstance(cat, dict) else cat
        print(f"  {a['name']:30s} price=${a.get('price', '0.00'):>7s}  category={cat_name}  campus={a.get('campus')}")

    # ── Activity groups (term-based offerings) ───────────────

    print("\n=== Activity Groups (first 10) ===")
    for i, g in enumerate(client.fixtures.list_activity_groups()):
        act = g.get("activity", {})
        act_name = act["name"] if isinstance(act, dict) else act
        signup = "open" if g.get("student_signup") else "closed"
        print(f"  {act_name} | year={g['year']} term={g['term']} | signup={signup} | max={g.get('max_students', 'unlimited')}")
        if i >= 9:
            break

    # ── Teams ────────────────────────────────────────────────

    print(f"\n=== Teams ({sum(1 for _ in client.fixtures.list_teams())} total) ===")
    for i, t in enumerate(client.fixtures.list_teams()):
        print(f"  {t.get('name'):35s} code={t.get('code', '')}")
        if i >= 14:
            print("  ...")
            break

    # ── Venues ───────────────────────────────────────────────

    print("\n=== Venues ===")
    for v in client.fixtures.list_venues():
        print(f"  {v.get('name')}")

    print("\n=== Venue Categories ===")
    for vc in client.fixtures.list_venue_categories():
        print(f"  {vc.get('name')}")

    # ── Schools (opposition / partner schools) ───────────────

    print("\n=== Schools ===")
    for s in client.fixtures.list_schools():
        print(f"  {s.get('name')}")

    # ── Fixture sessions (game/practice schedule) ────────────

    print("\n=== Fixture Sessions (first 10) ===")
    for i, s in enumerate(client.fixtures.list_sessions()):
        venue = s.get("venue", {})
        venue_name = venue.get("name", "") if isinstance(venue, dict) else venue
        local = s.get("local_team_name", "")
        opponent = s.get("opposing_team_name", "")
        print(f"  {s.get('event_date')} {s.get('start_time')}-{s.get('end_time')} | {local} vs {opponent} | venue={venue_name} | status={s.get('status')}")
        if i >= 9:
            break

    # ── Student activity enrolments ──────────────────────────

    print("\n=== Student Activities (first 10) ===")
    for i, sa in enumerate(client.fixtures.list_student_activities()):
        print(f"  student={sa.get('student')} group={sa.get('activity_group')} team={sa.get('team')}")
        if i >= 9:
            break

    # ── Attendance records ───────────────────────────────────

    print("\n=== Attendance (first 10) ===")
    for i, a in enumerate(client.fixtures.list_attendance()):
        print(f"  student={a.get('student')} session={a.get('session')} absent={a.get('absent')} late={a.get('late')}")
        if i >= 9:
            break

except PortalHQError as e:
    print(f"\nAPI error: {e}")
