from flask import Flask, render_template, request, redirect, url_for
import sqlite3

def init_db():
    conn = sqlite3.connect("votes.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dory_votes (
        name TEXT PRIMARY KEY,
        votes INTEGER
    )
    """)

    dories = [
        ("dory1",0),
        ("dory2",0),
        ("dory3",0),
        ("dory4",0),
        ("dory5",0),
        ("dory6",0),
        ("dory7",0),
        ("dory8",0),
        ("dory9",0)
    ]

    cursor.executemany("INSERT OR IGNORE INTO dory_votes VALUES (?,?)", dories)

    conn.commit()
    conn.close()

app = Flask(__name__)
exhibits = {
    "photo1": {
        "id": "slumped_dory",
        "top_title": "Exhibit 1",
        "title": "Slumped Dory",
        "year": "7/29/2023"
                "",
        "description": "Long day of humping",
        "image": "Dory1.jpeg"
    },
    "photo2": {
        "id": "birthday_dory",
        "top_title": "Exhibit 2",
        "title": "Birthday Dory",
        "year": "4/8/2024",
        "description": "Dory's first birthday",
        "image": "Dory2.jpg"
    },
    "photo3": {
        "id": "stare_dory",
        "top_title": "Exhibit 3",
        "title": "Thousand Yard Stare",
        "year": "10/26/2025",
        "description": "You gunna eat that",
        "image": "Dory3.jpeg"
    },
    "photo4": {
        "id": "sovereign_dory",
        "top_title": "Exhibit 4",
        "title": "The Small Sovereign",
        "year": "3/2/2026",
        "description": "Vertical Dory stands tall",
        "image": "Dory4.jpeg"
    },
    "photo5": {
        "id": "puppy_dory",
        "top_title": "Exhibit 5",
        "title": "Puppy Dory",
        "year": "7/20/2023",
        "description": "Dory observing her domain.",
        "image": "Dory5.jpeg"
    },
    "photo6": {
        "id": "snow_dory",
        "top_title": "Exhibit 6",
        "title": "Snow Dory",
        "year": "12/9/2024",
        "description": "Dory surveying the snowy landscape.",
        "image": "Dory6.jpeg"
    },
    "photo7": {
        "id": "dolled_dory",
        "top_title": "Exhibit 7",
        "title": "Dolled Up Dory",
        "year": "12/25/2025",
        "description": "Dory resting in familiar company.",
        "image": "Dory7.jpeg"
    },
    "photo8": {
        "id": "face_off_dory",
        "top_title": "Exhibit 8",
        "title": "Face Off",
        "year": "5/24/2025",
        "description": "Dory studying the mysterious cat.",
        "image": "Dory8.jpeg"

    },
    "photo9": {
        "id": "puppy_eyes_dory",
        "top_title": "Up Above",
        "title": "Title",
        "year": "8/1/2025",
        "description": "A hopeful gaze from Dory.",
        "image": "Dory9.jpeg"

    }

}

@app.route("/")
def home():
    conn = sqlite3.connect("votes.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name, votes FROM dory_votes")

    rows = cursor.fetchall()

    conn.close()

    votes = {}

    for row in rows:
        votes[row[0]] = row[1]

    return render_template("home.html", votes=votes)

@app.route("/memory/<name>")
def memory_page(name):
    exhibit = exhibits[name]
    return render_template("memory1.html", exhibit=exhibit)

@app.route("/vote", methods=["POST"])
def vote():

    chosen = request.form["dory"]

    conn = sqlite3.connect("votes.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE dory_votes
    SET votes = votes + 1
    WHERE name = ?
    """,(chosen,))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))
@app.route("/page2")
def page2():
    return render_template("page2.html")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)