from flask import Blueprint, render_template, request, flash, redirect, url_for, send_file, session, after_this_request
import os, csv, json
from werkzeug.utils import secure_filename
from flask import jsonify

# === Path setup (root-level uploads/converted folders) ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..'))
UPLOAD_FOLDER = os.path.join(PROJECT_ROOT, 'uploads')
CONVERTED_FOLDER = os.path.join(PROJECT_ROOT, 'converted')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CONVERTED_FOLDER, exist_ok=True)


# === Path setup (root-level uploads/converted folders) ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..'))
UPLOAD_FOLDER = os.path.join(PROJECT_ROOT, 'uploads')
CONVERTED_FOLDER = os.path.join(PROJECT_ROOT, 'converted')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CONVERTED_FOLDER, exist_ok=True)

main = Blueprint('main', __name__)

# === Allowed file type check ===
def allowed_file(filename):
    return filename.lower().endswith('.csv')


# === Home route ===
@main.route('/')
def index():
    """Home page — clears session only on actual refresh, not after conversion."""
    if not session.get('conversion_done'):
        # User just refreshed or revisited home manually
        session.pop('download_link', None)
        session.pop('conversion_status', None)
    else:
        # Reset flag after showing once
        session.pop('conversion_done', None)

    return render_template('upload.html', download_link=session.get('download_link'))


# === Upload route ===
@main.route('/upload', methods=['POST'])
def upload_file():
    """Handles file upload and validation."""
    if 'file' not in request.files:
        flash('No file part', 'error')
        return redirect(url_for('main.index'))

    file = request.files['file']
    if file.filename == '':
        flash('No selected file', 'error')
        return redirect(url_for('main.index'))

    if not allowed_file(file.filename):
        flash('Only .csv files are allowed!', 'error')
        return redirect(url_for('main.index'))

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # ✅ New: file size validation (max 5 MB)
    if os.path.getsize(filepath) > 5 * 1024 * 1024:
        os.remove(filepath)
        flash('File too large! Maximum size is 5 MB.', 'error')
        return redirect(url_for('main.index'))

    flash(f'File "{filename}" uploaded successfully!', 'success')
    return redirect(url_for('main.convert_file', filename=filename))


# === Convert route ===
@main.route('/convert/<filename>')
def convert_file(filename):
    """Converts uploaded CSV to JSON."""
    csv_path = os.path.join(UPLOAD_FOLDER, filename)
    json_filename = os.path.splitext(filename)[0] + '.json'
    json_path = os.path.join(CONVERTED_FOLDER, json_filename)

    if not os.path.exists(csv_path):
        flash('File not found for conversion.', 'error')
        return redirect(url_for('main.index'))

    try:
        with open(csv_path, 'r', encoding='utf-8') as csv_file:
            reader = csv.DictReader(csv_file)
            data = list(reader)

        with open(json_path, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4)

        flash('File converted successfully!', 'success')
        session['download_link'] = url_for('main.download_file', filename=json_filename)
        session['conversion_done'] = True  # 👈 marks that we just converted
        return redirect(url_for('main.index'))

    except Exception as e:
        flash(f'Error during conversion: {str(e)}', 'error')
        return redirect(url_for('main.index'))

# === Download route ===
@main.route('/download/<filename>')
def download_file(filename):
    """Downloads converted JSON file."""
    json_path = os.path.join(CONVERTED_FOLDER, filename)

    if not os.path.exists(json_path):
        flash('File not found.', 'error')
        return redirect(url_for('main.index'))

    @after_this_request
    def cleanup(response):
        # Prevent file lock issues on Windows
        try:
            response.call_on_close(lambda: os.close(os.open(json_path, os.O_RDONLY)))
        except Exception:
            pass
        return response

    return send_file(json_path, as_attachment=True, conditional=True)


@main.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint to verify API is running."""
    return jsonify({"status": "healthy"}), 200


# === Monitoring API Metrics ===
@main.route('/metrics', methods=['GET'])
def metrics():
    """Returns basic API metrics like disk usage and worker availability."""
    # --- Disk usage ---
    disk = shutil.disk_usage(PROJECT_ROOT)
    disk_metrics = {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "percent_used": round((disk.used / disk.total) * 100, 2)
    }

    # --- Worker availability (simulated since we have no worker queue) ---
    worker_status = {
        "workers_available": True,   # Fake value
        "worker_count": 1            # Fake single worker
    }

    # --- App memory usage ---
    process = psutil.Process()
    memory_info = process.memory_info().rss / (1024 ** 2)

    memory_metrics = {
        "app_memory_mb": round(memory_info, 2)
    }

    # --- Combine all metrics ---
    return jsonify({
        "status": "ok",
        "disk": disk_metrics,
        "workers": worker_status,
        "memory": memory_metrics
    }), 200
