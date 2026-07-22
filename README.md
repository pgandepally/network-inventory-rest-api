# Network Inventory REST API

A small Flask REST API that serves and manages a network device inventory (CRUD operations) — the kind of internal API real teams build in front of NetBox or a database so other tools (scripts, Ansible dynamic inventory, dashboards) can query device data consistently.

## Why this project exists

Automation engineers don't just consume APIs (like NetBox's) — they also build small internal ones, wrapping a data source in a clean interface for other tools to use. This project demonstrates that side of the skill set: designing and implementing a REST API, not just calling one.

## What it demonstrates

- Building a REST API with Flask (GET, POST, PUT, DELETE)
- Proper HTTP status codes and JSON request/response handling
- Simple persistent storage (JSON file, swappable for a real database)
- API design that could back an Ansible dynamic inventory script

## Tech stack

Python 3.10+, Flask

## Project structure

```
09-network-inventory-rest-api/
├── app.py
├── inventory.json
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python app.py
# API now running at http://localhost:5000
```

### Endpoints

| Method | Path              | Description              |
|--------|-------------------|--------------------------|
| GET    | /devices          | List all devices         |
| GET    | /devices/<hostname> | Get one device          |
| POST   | /devices          | Add a new device         |
| PUT    | /devices/<hostname> | Update an existing device |
| DELETE | /devices/<hostname> | Remove a device         |

## Sample usage

```bash
curl http://localhost:5000/devices

curl -X POST http://localhost:5000/devices \
  -H "Content-Type: application/json" \
  -d '{"hostname": "branch-sw05", "ip": "10.20.50.1", "vendor": "cisco_ios", "site": "Branch-5"}'
```

## Sample output

```json
[
  {"hostname": "core-sw01", "ip": "10.10.10.1", "vendor": "cisco_ios", "site": "HQ"},
  {"hostname": "edge-rtr01", "ip": "10.10.10.2", "vendor": "cisco_ios", "site": "HQ"}
]
```

## Possible extensions

- Swap the JSON file for a real database (SQLite/PostgreSQL) using SQLAlchemy
- Add this as an Ansible dynamic inventory source (`ansible-inventory -i inventory_api.py --list`)
- Add authentication (API key header) before exposing this beyond localhost
