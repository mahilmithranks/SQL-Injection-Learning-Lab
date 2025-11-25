SQL Injection Learning Lab (Docker-Based)
📘 Concept

This project demonstrates SQL Injection, a common beginner-level cybersecurity vulnerability that occurs when user input is embedded into SQL queries without validation.

Learners can safely practice performing SQL injection attacks inside a controlled Docker environment.

🧱 Architecture
Container 1 — web

Vulnerable Flask web application

Routes:

/login – vulnerable authentication

/search – vulnerable user search

/safe-login – secure parameterized query example

Uses SQLite database

Automatically initializes sample users

Container 2 — attacker

Python container

Contains exploit.py

Demonstrates:

Authentication bypass

Data extraction

Connected only to internal Docker network

🛠 How It Works

Learners can:

✔ Observe SQL injection manually

Bypass login using:

anything' OR '1'='1


Extract all users using:

%' OR '1'='1

✔ Compare vulnerable vs secure code

/login vs /safe-login

✔ Run attacker script
docker exec -it sqlinj_attacker bash
python exploit.py

📦 Repository Structure
sql-injection-lab/
│
├── docker-compose.yml
│
├── web/
│   ├── Dockerfile
│   ├── app.py
│   ├── init_db.py
│   ├── requirements.txt
│   └── data/
│
└── attacker/
    ├── Dockerfile
    ├── exploit.py
    └── requirements.txt

▶ Setup Instructions
1. Clone the repository
git clone <your-repo-url>
cd sql-injection-lab

2. Start the lab
docker compose up --build

3. Access the vulnerable app
http://127.0.0.1:8000

4. Run the attacker
docker exec -it sqlinj_attacker bash
python exploit.py

5. Stop the environment
docker compose down

🔒 Why This Lab Is Safe

Runs only on 127.0.0.1

Uses private Docker network

SQLite database file resets automatically

No external exposure

Designed purely for educational use

🗺 Diagram
         ┌──────────────────┐         ┌────────────────────┐
         │   Attacker Box   │ ----->  │ Vulnerable Web App │
         │ (exploit.py)     │         │   (Flask + SQLite) │
         └──────────────────┘         └────────────────────┘
                    \                       /
                     \                     /
                      └──── Docker Network ┘

📚 Learning Outcomes

After completing this lab, learners will understand:

How SQL injection works

How attackers exploit dynamic queries

How insecure coding leads to vulnerabilities

How parameterized queries prevent SQL injection

🏁 Final Notes

This is a beginner-friendly, reproducible, isolated, and safe cybersecurity hands-on lab designed entirely using Docker.


![alt text](image.png)



![alt text](image-1.png)


![alt text](image-2.png)


![alt text](image-3.png)