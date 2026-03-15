# portalhq-python

Python SDK for the [PortalHQ](https://portalhq.com.au) API — a school portal platform by TeamHQ.

## Installation

```bash
pip install portalhq
```

Or install from source:

```bash
pip install -e ".[dev]"
```

## Quick Start

### 1. Set up credentials

Create a `.env` file (or export environment variables):

```bash
PORTALHQ_URL="https://portal.yourschool.edu.au/"
PORTALHQ_TOKEN="your-api-token-here"
```

> **Note:** Each school has its own PortalHQ domain (e.g. `portal.cas.edu.au`, `news.bcc.net.au`, `news.danebank.nsw.edu.au`). Use the base URL of your school's PortalHQ instance.

### 2. Use the SDK

```python
from portalhq import PortalHQClient

client = PortalHQClient()

# List all campuses
for campus in client.campuses.list():
    print(campus["name"])

# Get a specific member
member = client.members.get("member-uuid")

# Create an event
event = client.events.create({
    "name": "Sports Day",
    "start_date": "2026-03-20",
    "end_date": "2026-03-20",
})
```

You can also pass credentials directly:

```python
client = PortalHQClient(
    base_url="https://portal.yourschool.edu.au",
    token="your-api-token",
)
```

Or use as a context manager:

```python
with PortalHQClient() as client:
    for campus in client.campuses.list():
        print(campus["name"])
```

## Features

- **16 resource modules** covering all 144 PortalHQ API endpoints
- **Lazy pagination** — `PaginatedIterator` auto-fetches pages as you iterate
- **Token authentication** — DRF-style `Authorization: Token ...` header
- **Typed** — includes `py.typed` marker for editor support
- **Error handling** — specific exception types for common HTTP errors
- **Logging** — enable with `logging.getLogger("portalhq").setLevel(logging.DEBUG)`

## Available Resources

| Resource | Description |
|----------|-------------|
| `client.absences` | Student absences and absence categories |
| `client.activity_rolls` | Activity rolls and schedule |
| `client.availabilities` | Staff availabilities and schedule dates |
| `client.campuses` | Campus management (CRUD) |
| `client.events` | Events, categories, locations, types, cost centres, approval groups, expenditure codes |
| `client.fixtures` | Activities, groups, sessions, teams, venues, venue categories, time slots, rolls, schools |
| `client.links` | Links and link categories |
| `client.medical` | Medical conditions |
| `client.members` | Members, students, parents, staff, student flags (v1 & v2) |
| `client.newsroom` | Campaigns, templates, contacts, mailing lists, sections, rules, custom fields |
| `client.parental_permissions` | Parental permission categories and permissions |
| `client.reports` | Academic report periods and student academic reports |
| `client.resources` | Portal resources and resource categories |
| `client.scheduler` | Scheduler, break times, and configuration |
| `client.staff_activities` | Room changes, staff absences, staff replacements, yard duty |
| `client.todos` | Todos |

## Pagination

List endpoints return a `PaginatedIterator` that lazily fetches pages:

```python
# Iterate all items (fetches pages automatically)
for member in client.members.list():
    print(member["first_name"])

# Limit to first N items
for i, member in enumerate(client.members.list()):
    if i >= 10:
        break
    print(member["first_name"])
```

## Error Handling

The SDK raises specific exceptions for HTTP errors:

```python
from portalhq import (
    PortalHQError,
    NotFoundError,
    AuthenticationError,
    ValidationError,
    RateLimitError,
)

try:
    client.campuses.get("nonexistent-id")
except NotFoundError as e:
    print(f"Not found: {e.detail}")
except AuthenticationError:
    print("Invalid or expired token")
except ValidationError as e:
    print(f"Bad request: {e.detail}")
except RateLimitError as e:
    print(f"Rate limited. Retry after {e.retry_after} seconds")
except PortalHQError as e:
    print(f"Unexpected API error: {e}")
```

Exception hierarchy:

```
PortalHQError
└── APIError (status_code, detail, response)
    ├── AuthenticationError (401)
    ├── ValidationError (400)
    ├── ForbiddenError (403)
    ├── NotFoundError (404)
    └── RateLimitError (429, retry_after)
```

## CRUD Operations

Most resources support standard CRUD operations:

```python
# List (paginated)
items = client.campuses.list()

# Get by ID
campus = client.campuses.get("uuid-here")

# Create
new_campus = client.campuses.create({"name": "Main Campus"})

# Full update
client.campuses.update("uuid", {"name": "Updated Campus"})

# Partial update
client.campuses.partial_update("uuid", {"name": "Renamed"})

# Delete
client.campuses.delete("uuid")
```

## Examples

See the [`examples/`](examples/) directory for runnable scripts:

- [`basic_usage.py`](examples/basic_usage.py) — list campuses and members
- [`list_members.py`](examples/list_members.py) — pagination walkthrough
- [`manage_events.py`](examples/manage_events.py) — CRUD with error handling
- [`all_resources.py`](examples/all_resources.py) — tour of all 16 resource modules
- [`events_deep_dive.py`](examples/events_deep_dive.py) — events, types, locations, occurrences
- [`newsroom_deep_dive.py`](examples/newsroom_deep_dive.py) — campaigns, lists, contacts, rules, stats
- [`fixtures_and_sport.py`](examples/fixtures_and_sport.py) — activities, teams, venues, sessions, attendance

## Logging

The SDK uses Python's standard `logging` module under the `portalhq` logger name. To enable debug logging:

```python
import logging
logging.getLogger("portalhq").setLevel(logging.DEBUG)
logging.basicConfig()
```

## Development

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run unit tests
pytest tests/test_unit.py -v

# Run integration tests (requires .env with credentials)
pytest tests/test_integration.py -v
```

## License

MIT — see [LICENSE](LICENSE).
