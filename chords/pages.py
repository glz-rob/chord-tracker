from flask import Blueprint, redirect, render_template, request, url_for

from chords.db import get_db

bp = Blueprint("chords", __name__)


@bp.route("/")
def songs():
    db = get_db()
    songs = db.execute(
        "SELECT title, id FROM songs ORDER BY title",
    ).fetchall()
    return render_template("pages/song_list.html", songs=songs)


@bp.route("/song/<int:id>")
def song(id=None):
    db = get_db()

    song = db.execute(
        "SELECT title, lyrics FROM songs WHERE id = (?)",
        (id,),
    ).fetchone()

    return render_template("pages/song.html", song=song)


@bp.route("/song/add", methods=("GET", "POST"))
def add_song():
    if request.method == "POST":
        title = request.form["title"]
        lyrics = request.form["lyrics"]
        db = get_db()
        error = None

        if not title:
            error = "Title is required."

        if error is None:
            db.execute(
                "INSERT INTO songs (title, lyrics) VALUES (?, ?)",
                (
                    title,
                    lyrics,
                ),
            )
            db.commit()
            return redirect(url_for("chords.songs"))

    return render_template("pages/add_song.html")
