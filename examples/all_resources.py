"""Comprehensive tour of all 16 PortalHQ SDK resource modules.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import NotFoundError, PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)


def heading(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def safe(fn, label: str = "") -> None:
    """Run fn, catch and display any API errors."""
    try:
        fn()
    except PortalHQError as e:
        print(f"  [{label or 'error'}] {e}")


# ── 1. Campuses ──────────────────────────────────────────────

heading("CAMPUSES")
for campus in client.campuses.list():
    print(f"  {campus['name']} (id={campus['id']})")


# ── 2. Members ───────────────────────────────────────────────

heading("MEMBERS (v2) — first 5")
for i, m in enumerate(client.members.list_v2()):
    print(f"  {m['first_name']} {m['last_name']} <{m['email']}> active={m['is_active']}")
    if i >= 4:
        break

heading("STUDENTS (v2) — first 5")
for i, s in enumerate(client.members.list_students_v2()):
    print(f"  sis_id={s.get('sis_id')}  campus={s.get('campus')}  year={s.get('academic_year')}")
    if i >= 4:
        break

heading("PARENTS (v2) — first 5")
for i, p in enumerate(client.members.list_parents()):
    print(f"  sis_id={p.get('sis_id')}  relation={p.get('relation_to_student')}")
    if i >= 4:
        break

heading("STAFF (v2) — first 5")
for i, s in enumerate(client.members.list_staffs()):
    print(f"  sis_id={s.get('sis_id')}  position={s.get('position')}  teacher_code={s.get('teacher_code')}")
    if i >= 4:
        break

heading("STUDENT PARENTS — first 5")
for i, sp in enumerate(client.members.list_student_parents()):
    print(f"  student={sp.get('student_id')}  parent={sp.get('parent_id')}")
    if i >= 4:
        break


# ── 3. Events ────────────────────────────────────────────────

heading("EVENTS — first 5")
for i, e in enumerate(client.events.list()):
    print(f"  {e.get('title', 'N/A')} | {e.get('start')} | type={e.get('eventtype_name')}")
    if i >= 4:
        break

heading("EVENT CATEGORIES")
for c in client.events.list_categories():
    print(f"  {c.get('name')}")

heading("EVENT TYPES")
for t in client.events.list_types():
    print(f"  {t.get('name')}")

heading("EVENT LOCATIONS — first 10")
for i, loc in enumerate(client.events.list_locations()):
    print(f"  {loc.get('name')}")
    if i >= 9:
        break

heading("EVENT OCCURRENCES (2026) — first 5")
safe(lambda: [
    print(f"  {o['title']} | {o['start']}")
    for i, o in enumerate(client.events.list_occurrences(start="2026-01-01", end="2026-12-31"))
    if i < 5
])

heading("APPROVAL GROUPS")
for g in client.events.list_approval_groups():
    print(f"  {g.get('name')}")


# ── 4. Newsroom ──────────────────────────────────────────────

heading("CAMPAIGNS — first 5")
for i, c in enumerate(client.newsroom.list_campaigns()):
    print(f"  \"{c['name']}\" subject=\"{c['subject']}\" sent={c['sent']} opens={c['opens']} clicks={c['clicks']}")
    if i >= 4:
        break

heading("TEMPLATES")
for t in client.newsroom.list_templates():
    print(f"  \"{t['name']}\" shared={t['shared']} type={t.get('template_type')}")

heading("MAILING LISTS")
for ml in client.newsroom.list_lists():
    subs = ml.get("subscribers", [])
    print(f"  \"{ml['name']}\" subscribers={len(subs) if isinstance(subs, list) else subs}")

heading("CONTACTS (staff) — first 5")
for i, c in enumerate(client.newsroom.list_staff_contacts()):
    print(f"  {c['first_name']} {c['last_name']} <{c['email']}> subscriber={c['subscriber']}")
    if i >= 4:
        break

heading("LIST TYPES")
for lt in client.newsroom.list_list_types():
    print(f"  {lt.get('public_title')}")

heading("CUSTOM FIELDS")
for cf in client.newsroom.list_custom_fields():
    print(f"  {cf['label']} (name={cf['name']}, type={cf['datatype']})")

heading("RULES")
for r in client.newsroom.list_rules():
    print(f"  {r['method_type']} {r['field_name']} {r['lookup_type']} \"{r['field_value']}\"")

heading("SECTIONS")
for s in client.newsroom.list_sections():
    print(f"  {s.get('name')} (order={s.get('order')})")

heading("PUBLIC ISSUES")
for iss in client.newsroom.list_public_issues():
    print(f"  slug={iss.get('slug')} published={iss.get('published')}")


# ── 5. Fixtures ──────────────────────────────────────────────

heading("ACTIVITIES — first 5")
for i, a in enumerate(client.fixtures.list_activities()):
    print(f"  {a['name']} code={a.get('code')} price={a.get('price')}")
    if i >= 4:
        break

heading("ACTIVITY CATEGORIES")
for c in client.fixtures.list_activity_categories():
    print(f"  {c['name']} code={c.get('code')}")

heading("ACTIVITY GROUPS — first 5")
for i, g in enumerate(client.fixtures.list_activity_groups()):
    act = g.get("activity", {})
    name = act["name"] if isinstance(act, dict) else act
    print(f"  {name} year={g['year']} term={g['term']} max_students={g.get('max_students')}")
    if i >= 4:
        break

heading("TEAMS — first 10")
for i, t in enumerate(client.fixtures.list_teams()):
    print(f"  {t.get('name')} code={t.get('code')}")
    if i >= 9:
        break

heading("VENUES")
for v in client.fixtures.list_venues():
    print(f"  {v.get('name')}")

heading("VENUE CATEGORIES")
for vc in client.fixtures.list_venue_categories():
    print(f"  {vc.get('name')}")

heading("SCHOOLS")
for s in client.fixtures.list_schools():
    print(f"  {s.get('name')}")

heading("FIXTURE SESSIONS — first 5")
for i, s in enumerate(client.fixtures.list_sessions()):
    print(f"  date={s.get('event_date')} {s.get('start_time')}-{s.get('end_time')} status={s.get('status')}")
    if i >= 4:
        break

heading("STUDENT ACTIVITIES — first 5")
for i, sa in enumerate(client.fixtures.list_student_activities()):
    print(f"  student={sa.get('student')} activity_group={sa.get('activity_group')}")
    if i >= 4:
        break

heading("ATTENDANCE — first 5")
for i, a in enumerate(client.fixtures.list_attendance()):
    print(f"  student={a.get('student')} session={a.get('session')} absent={a.get('absent')}")
    if i >= 4:
        break


# ── 6. Absences ──────────────────────────────────────────────

heading("ABSENCE CATEGORIES")
for c in client.absences.list_categories():
    print(f"  {c.get('name')} label={c.get('label')}")

heading("STUDENT ABSENCES — first 5")
for i, a in enumerate(client.absences.list()):
    print(f"  date={a.get('absent_date')} type={a.get('absent_type')} reason={a.get('reason')}")
    if i >= 4:
        break


# ── 7. Staff Activities ──────────────────────────────────────

heading("STAFF ABSENCES — first 5")
for i, sa in enumerate(client.staff_activities.list_staff_absences()):
    print(f"  staff={sa.get('staff')} date={sa.get('absent_date')} period={sa.get('period')}")
    if i >= 4:
        break

heading("STAFF REPLACEMENTS — first 5")
for i, sr in enumerate(client.staff_activities.list_staff_replacements()):
    print(f"  absent={sr.get('absent_staff')} replacement={sr.get('replacement_staff')} date={sr.get('replacement_date')}")
    if i >= 4:
        break

heading("YARD DUTIES — first 5")
for i, yd in enumerate(client.staff_activities.list_yard_duties()):
    print(f"  teacher={yd.get('teacher_name')} duty={yd.get('yard_duty_name')} date={yd.get('yard_duty_date')}")
    if i >= 4:
        break


# ── 8. Other resources ───────────────────────────────────────

heading("SCHEDULER — first 5")
for i, s in enumerate(client.scheduler.list()):
    print(f"  time={s.get('time')} display={s.get('display_time')} fixed_only={s.get('is_fixed_time_only')}")
    if i >= 4:
        break

heading("LINKS")
for l in client.links.list():
    print(f"  {l.get('label') or '(no label)'} -> {l.get('url', '')[:60]}")

heading("LINK CATEGORIES")
for c in client.links.get_category_list():
    print(f"  {c['name']} ({c['link_count']} links)")

heading("RESOURCES — first 5")
for i, r in enumerate(client.resources.list()):
    print(f"  \"{r.get('title')}\" categories={r.get('categories')}")
    if i >= 4:
        break

heading("AVAILABILITIES — first 5")
for i, a in enumerate(client.availabilities.list()):
    print(f"  staff={a.get('staff')} date={a.get('event_date')}")
    if i >= 4:
        break

heading("ACTIVITY ROLLS — first 5")
for i, r in enumerate(client.activity_rolls.list()):
    print(f"  group={r.get('activity_group')} student={r.get('student_name')} activity={r.get('activity_name')}")
    if i >= 4:
        break

heading("PARENTAL PERMISSION CATEGORIES")
for c in client.parental_permissions.list_categories():
    print(f"  {c.get('id')} name={c.get('name')}")

heading("PARENTAL PERMISSIONS — first 5")
for i, p in enumerate(client.parental_permissions.list()):
    print(f"  category={p.get('category')} reason={p.get('reason')}")
    if i >= 4:
        break

heading("MEDICAL CONDITIONS")
for m in client.medical.list():
    print(f"  {m.get('name')} student={m.get('student')}")

heading("REPORTS — ACADEMIC PERIODS")
for p in client.reports.list_periods():
    print(f"  {p.get('name')} year={p.get('year')} {p.get('start_date')} -> {p.get('end_date')}")


# ── Error handling demo ──────────────────────────────────────

heading("ERROR HANDLING")
try:
    client.campuses.get("00000000-0000-0000-0000-000000000000")
except NotFoundError as e:
    print(f"  NotFoundError: {e.detail}")

print("\nDone.")
