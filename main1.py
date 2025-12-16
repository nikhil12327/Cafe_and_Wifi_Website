from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect("cafes.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    conn = get_db_connection()
    cafes = conn.execute("SELECT * FROM cafe").fetchall()
    conn.close()
    return render_template("index.html", cafes=cafes)


@app.route("/add", methods=["GET", "POST"])
def add_cafe():
    if request.method == "POST":
        data = request.form

        conn = get_db_connection()
        conn.execute("""
        INSERT INTO cafe(
        name, map_url, img_url, location,
        has_wifi, has_sockets, has_toilet,
        can_take_calls, seats, coffee_price
        )
        VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"],
            data["map_url"],
            data["img_url"],
            data["location"],
            int("has_wifi" in data),
            int("has_sockets" in data),
            int("has_toilet" in data),
            int("can_take_calls" in data),
            data["seats"],
            data["coffee_price"]
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    return render_template("add.html")

@app.route("/delete/<int:cafe_id>", methods=["POST"])
def delete_cafe(cafe_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM cafe WHERE id = ?",(cafe_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
