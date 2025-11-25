# SQL Injection Learning Lab (Docker)

## Concept
This lab demonstrates **SQL Injection (SQLi)** using a deliberately vulnerable Flask app backed by SQLite. Learners will see how injecting specially crafted input can bypass authentication and exfiltrate data. A "safe" route is included to compare parameterized queries.

## Services
- `web` — Vulnerable Flask web application (exposes port `127.0.0.1:8000` on host).
- `attacker` — Small Python container with `exploit.py` to demonstrate injection.

Everything runs locally inside a Docker network and the web port is bound to `127.0.0.1` to avoid remote exposure.

## Files
- `docker-compose.yml` — orchestrates the two services.
- `web/` — Flask app, Dockerfile, DB init script.
- `attacker/` — attacker container and exploit script.

## Why this is safe and reproducible
- Uses SQLite (no external DB server).
- The web port is bound to `127.0.0.1` (loopback) so the app is not reachable from outside your machine.
- The vulnerable code runs inside containers and the data is in a local `web/data` folder for easy teardown.
- Repeatable: `init_db.py` creates a fresh DB if missing.

## Setup & Run
1. Build & start containers:
   ```bash
   docker compose up --build


![alt text](image.png)



![alt text](image-1.png)


![alt text](image-2.png)


![alt text](image-3.png)