import os
import psycopg
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Товары</title>
<style>:root{color-scheme:light dark}body{font:18px/1.5 system-ui,sans-serif;max-width:32rem;margin:2rem auto;padding:0 1rem}</style>
<h1>Товары из базы</h1>
<ul>
{% for name in items %}<li>{{ name }}</li>
{% endfor %}</ul>
</html>"""

def query(sql):
    with psycopg.connect(
        host=os.environ["DB_HOST"], port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"], user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"], connect_timeout=5,
    ) as conn:
        return conn.execute(sql).fetchall()

@app.get("/")
def index():
    return render_template_string(PAGE, items=[r[0] for r in query("SELECT name FROM items ORDER BY id")])

@app.get("/health")
def health():
    query("SELECT 1")
    return {"status": "ok", "db": "connected"}
