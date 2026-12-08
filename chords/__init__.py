import os

from flask import Flask

from chords import pages


def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE=os.path.join(app.instance_path, "chords.sqlite"),
    )

    app.config.from_pyfile("config.py", silent=True)
    os.makedirs(app.instance_path, exist_ok=True)

    from . import db

    db.init_app(app)
    app.register_blueprint(pages.bp)

    return app
