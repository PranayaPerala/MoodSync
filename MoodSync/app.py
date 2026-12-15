import json, os, sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("MOODSYNC_SECRET", "change-this-secret-before-deployment")
DB = os.path.join(app.root_path, "moodsync.db")
SONGS_FILE = os.path.join(app.root_path, "songs.json")

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS playlists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            song_ids TEXT NOT NULL DEFAULT '[]',
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

def load_songs():
    with open(SONGS_FILE, encoding="utf-8") as f:
        return json.load(f)

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "info")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def index():
    songs = load_songs()
    return render_template("index.html", songs=songs,
        languages=sorted(set(s["language"] for s in songs)),
        moods=sorted(set(m for s in songs for m in s["moods"])),
        username=session.get("username"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        email = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        if not username or not email or len(password) < 8:
            flash("Enter a username, valid email, and password of at least 8 characters.", "error")
            return render_template("register.html")
        try:
            with db() as conn:
                conn.execute("INSERT INTO users(username,email,password_hash) VALUES(?,?,?)",
                    (username,email,generate_password_hash(password)))
            flash("Account created. You can now log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.", "error")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        with db() as conn:
            user = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("index"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))

@app.route("/api/songs")
def api_songs():
    songs = load_songs()
    mood = request.args.get("mood","").strip().lower()
    language = request.args.get("language","").strip().lower()
    query = request.args.get("q","").strip().lower()
    if mood:
        songs = [s for s in songs if mood in [m.lower() for m in s["moods"]]]
    if language and language != "all":
        songs = [s for s in songs if s["language"].lower() == language]
    if query:
        songs = [s for s in songs if query in " ".join([s["title"],s["artist"],s["movie"],s["language"]]).lower()]
    return jsonify(songs)

@app.route("/playlist", methods=["POST"])
@login_required
def save_playlist():
    name = request.form.get("name","My playlist").strip() or "My playlist"
    ids = request.form.get("song_ids","[]")
    try:
        parsed = json.loads(ids)
        if not isinstance(parsed,list): raise ValueError()
    except Exception:
        flash("Could not save playlist.", "error")
        return redirect(url_for("index"))
    with db() as conn:
        conn.execute("INSERT INTO playlists(user_id,name,song_ids) VALUES(?,?,?)",
                     (session["user_id"],name,json.dumps(parsed)))
    flash("Playlist saved to your account.", "success")
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status":"ok","songs":len(load_songs())}

if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="127.0.0.1", port=5000)
