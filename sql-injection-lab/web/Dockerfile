FROM python:3.11-slim

WORKDIR /app

# put requirements first so Docker caches them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ensure the data folder exists
RUN mkdir -p /app/data

ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_RUN_PORT=8000

# Run an init db script to create sample data if not present
CMD ["bash", "-lc", "python init_db.py && flask run --host=0.0.0.0 --port=8000"]
