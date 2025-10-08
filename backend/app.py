from flask import Flask, request, jsonify
import os, psycopg2

app = Flask(__name__)

DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "namesdb")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "pass")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )

@app.get("/api/names")
def list_names():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name, created_at FROM names ORDER BY id;")
        rows = cur.fetchall()
    return jsonify([{"id": r[0], "name": r[1], "created_at": r[2].isoformat()} for r in rows])

@app.post("/api/names")
def add_name():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    if not name or len(name) > 50:
        return jsonify({"error": "name required (1-50 chars)"}), 400
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO names(name) VALUES(%s) RETURNING id;", (name,))
        new_id = cur.fetchone()[0]
        conn.commit()
    return jsonify({"id": new_id, "name": name}), 201

@app.delete("/api/names/<int:item_id>")
def delete_name(item_id):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM names WHERE id=%s RETURNING id;", (item_id,))
        deleted = cur.fetchone()
        conn.commit()
    if not deleted:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": item_id})
