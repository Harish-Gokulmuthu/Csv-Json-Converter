import os
from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = 'supersecretkey'

    # Base directory = project root
    base_dir = os.path.abspath(os.path.dirname(__file__))  # this points to /app
    project_root = os.path.dirname(base_dir)  # go one level up → project root

    # Use folders in project root
    app.config['UPLOAD_FOLDER'] = os.path.join(project_root, 'uploads')
    app.config['CONVERTED_FOLDER'] = os.path.join(project_root, 'converted')
    app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB limit

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['CONVERTED_FOLDER'], exist_ok=True)

    from app.routes import main
    app.register_blueprint(main)

    return app
