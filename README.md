# Dockerized Visit Counter
Flask app with a PostgreSQL database, run with Docker Compose.

## Run
    cp .env.example .env    # then set your own password
    docker compose up -d --build
    curl http://localhost:5000
