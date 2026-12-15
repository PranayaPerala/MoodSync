# MoodSync — Multilingual Mood Music Recommender

A Python + Flask + SQLite music discovery website with login, multilingual catalogue, mood filters, search, and saved playlists.

## Included
- 90+ starter song entries across Telugu, Hindi, Tamil, Kannada, Malayalam, Bengali, Marathi, Punjabi, English, Spanish, Korean, Japanese, Urdu and Arabic.
- Mood filters: Happy, Sad, Romantic, Energetic, Relaxed, Motivational, Party, Focus and Travel.
- Registration/login with Werkzeug password hashing and Flask sessions.
- SQLite users and saved playlists.
- Search by song, artist, movie, or language.
- Lyrics search links and YouTube search links for each track.
- Responsive dark UI.

## Run on Windows
1. Install Python 3.10+ from https://www.python.org/downloads/ (enable "Add Python to PATH").
2. Extract this ZIP.
3. Double-click `run_windows.bat`.
4. Open http://127.0.0.1:5000 in your browser.

## Run on macOS / Linux
```bash
chmod +x run_mac_linux.sh
./run_mac_linux.sh
```
Then open http://127.0.0.1:5000.

Or manually:
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Important notes
- The catalogue is a curated starter dataset, not an exhaustive catalogue of every language or song. Add entries to `songs.json` to expand it; keep each entry's fields consistent with existing entries.
- This project does not host or distribute copyrighted recordings or full copyrighted lyrics. "Listen" opens a YouTube search and "Lyrics" opens a web search so users can access authorized sources. A streaming provider/API integration and its required credentials would be needed for in-site licensed playback.
- Before public deployment, set a strong random `MOODSYNC_SECRET` environment variable, turn off Flask debug mode, use HTTPS, and add CSRF protection, rate limiting, email verification, and a production WSGI server.
