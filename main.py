import os
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()                                  # copies .env values into the environment
DATABASE_URL = os.environ["DATABASE_URL"]      # crashes loudly if missing, which is what we want

app = FastAPI()

@app.get("/health")
def health():
    with psycopg.connect(DATABASE_URL) as conn:               # opens a connection, closes it on exit
        version = conn.execute("select version()").fetchone()[0]
    return {"status": "ok", "postgres": version}