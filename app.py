# TC 205 step 4 - product search with SQL injection on purpose.
# The SAME file is in the GitHub repo (SAST) and runs on the test website (DAST).
import os
import sqlite3
from html import escape

from flask import Flask, request

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shop.db")


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")
    if con.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
        con.executemany("INSERT INTO products (name, price) VALUES (?, ?)",
                        [("apple", 100), ("banana", 80), ("cherry", 300)])
        con.commit()
    return con


@app.route("/")
def home():
    return '<h1>TC 205 step 4</h1><p><a href="/s5/search?name=apple">Product search</a></p>'


@app.route("/s5/search")
def search():
    name = request.args.get("name", "")
    cur = get_db().cursor()
    try:
        cur.execute("SELECT id, name, price FROM products WHERE name = '" + name + "'")
        rows = cur.fetchall()
    except sqlite3.Error as e:
        return "<h1>Search error</h1><p>Database error: " + escape(str(e)) + "</p>", 500
    items = "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(escape(str(v)) for v in r) for r in rows)
    return ('<h1>Product search</h1><form method="GET" action="/s5/search">'
            '<input name="name" value="' + escape(name) + '"><button type="submit">Search</button></form>'
            "<p>" + str(len(rows)) + " product(s) found.</p><table>" + items + "</table>")


if __name__ == "__main__":
    app.run()
