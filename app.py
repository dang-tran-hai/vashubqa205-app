# TC 205 step 4 - product search with SQL injection on purpose (same logic as /s5/search on vashubqa205)
import sqlite3
from flask import Flask, request

app = Flask(__name__)


def get_db():
    con = sqlite3.connect("shop.db")
    con.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")
    return con


@app.route("/s5/search")
def search():
    name = request.args.get("name", "")
    cur = get_db().cursor()
    cur.execute("SELECT id, name, price FROM products WHERE name = '" + name + "'")
    rows = cur.fetchall()
    return {"count": len(rows), "products": rows}


if __name__ == "__main__":
    app.run()
