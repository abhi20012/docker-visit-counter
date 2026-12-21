import psycopg
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    # Connection settings come from PG* environment variables
    with psycopg.connect() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")
        conn.execute("INSERT INTO visits DEFAULT VALUES")
        count = conn.execute("SELECT COUNT(*) FROM visits").fetchone()[0]
    return f"Hello from my container! Visits: {count}\n"

@app.route("/health")
def health():
    return {"status": "broken"}