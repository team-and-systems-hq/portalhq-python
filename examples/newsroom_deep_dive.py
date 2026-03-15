"""Deep dive into the Newsroom module — email campaigns, mailing lists,
contacts, templates, rules, and public newsletter content.

Requires PORTALHQ_URL and PORTALHQ_TOKEN to be set.
"""

from portalhq import PortalHQClient, PortalHQError

try:
    client = PortalHQClient()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise SystemExit(1)


try:
    # ── Mailing Lists with subscriber details ────────────────

    print("=== Mailing Lists ===")
    for ml in client.newsroom.list_lists():
        subs = ml.get("subscribers", [])
        unsubs = ml.get("unsubscribers", [])
        print(f"\n  List: \"{ml['name']}\"")
        print(f"    Filter match: {ml['list_filter_match']}")
        print(f"    Subscribers: {len(subs) if isinstance(subs, list) else subs}")
        print(f"    Unsubscribers: {len(unsubs) if isinstance(unsubs, list) else unsubs}")
        if isinstance(subs, list):
            for s in subs[:3]:
                print(f"      - {s['first_name']} {s['last_name']} <{s['email']}>")

    # ── Campaigns with delivery stats ────────────────────────

    print("\n\n=== Campaigns with Stats ===")
    for c in client.newsroom.list_campaigns():
        status = "SENT" if c["status"] == 4 else "DRAFT"
        print(f"\n  \"{c['name']}\" [{status}]")
        print(f"    Subject: {c['subject']}")
        print(f"    Sender: {c.get('header_sender', '')} <{c.get('sender_email', '')}>")
        if c["status"] == 4:
            print(f"    Sent: {c['sent']} | Delivered: {c.get('delivered', 0)} | Bounced: {c.get('bounced', 0)}")
            print(f"    Opens: {c['opens']} (unique: {c.get('unique_opens', 0)}) | Clicks: {c['clicks']} (unique: {c.get('unique_recipient_clicks', 0)})")
        lists = c.get("mailing_lists", [])
        if lists:
            print(f"    Mailing lists: {lists}")

    # ── Dynamic rules that filter contacts into lists ────────

    print("\n\n=== Queryset Rules ===")
    for r in client.newsroom.list_rules():
        list_obj = r.get("list", {})
        list_name = list_obj.get("name", "") if isinstance(list_obj, dict) else list_obj
        print(f"  {r['method_type'].upper()} where {r['field_name']} {r['lookup_type']} \"{r['field_value']}\"")
        print(f"    Applied to list: \"{list_name}\"")

    # ── Custom contact fields ────────────────────────────────

    print("\n\n=== Custom Fields ===")
    for cf in client.newsroom.list_custom_fields():
        print(f"  {cf['label']:25s} type={cf['datatype']:6s} name={cf['name']}")

    # ── Contact detail with custom data ──────────────────────

    print("\n\n=== Contact Details (with custom data) ===")
    for c in client.newsroom.list_staff_contacts():
        print(f"\n  {c['first_name']} {c['last_name']} <{c['email']}>")
        print(f"    Address: {c.get('address', '')} {c.get('city', '')} {c.get('state', '')} {c.get('postcode', '')}")
        print(f"    Subscriber: {c['subscriber']} | Email verified: {c.get('is_email_verified', '')}")
        data = c.get("data", {})
        if data:
            print(f"    Custom data: {data}")

    # ── Newsletter sections ──────────────────────────────────

    print("\n\n=== Newsletter Sections ===")
    for s in client.newsroom.list_sections():
        print(f"  [{s.get('order', '?')}] {s.get('name', 'N/A')}")

    # ── Public newsletter issues ─────────────────────────────

    print("\n\n=== Public Newsletter Issues ===")
    for iss in client.newsroom.list_public_issues():
        print(f"  slug={iss.get('slug')} published={iss.get('published')}")
        print(f"    Publish to: parents={iss.get('publish_to_parents')} staff={iss.get('publish_to_staff')} students={iss.get('publish_to_students')}")
        if iss.get("full_url"):
            print(f"    URL: {iss['full_url']}")

except PortalHQError as e:
    print(f"\nAPI error: {e}")
