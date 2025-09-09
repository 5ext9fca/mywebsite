import os, re, json
from pathlib import Path

from flask import Flask, request, render_template, redirect, url_for, send_from_directory, jsonify, abort

from archive import Folder

STATIC_FOLDER = './static'
STORAGE_FOLDER = './storage'
ARCHIVE_FOLDER = './archive'
RECOMMENDED = json.load(open('recommended.json', 'r', encoding='utf-8'))
ALLOWED_EXTENSIONS = {'txt', 'docx', 'doc', 'xlsx', 'xls', 'pptx', 'ppt', 'pdf', 'png', 'jpg', 'jpeg', 'webp', 'mp4', 'mkv'}
UPLOAD_PASSWORD = os.environ['UPLOAD_PASSWORD']
SECRET_KEY = os.environ['SECRET_KEY']
DEBUG = os.environ['DEBUG'] == 'TRUE'

Path(STATIC_FOLDER).mkdir(parents=True, exist_ok=True)
Path(STORAGE_FOLDER).mkdir(parents=True, exist_ok=True)
Path(ARCHIVE_FOLDER).mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.debug = DEBUG
app.config['STATIC_FOLDER'] = STATIC_FOLDER
app.config['STORAGE_FOLDER'] = STORAGE_FOLDER
app.config['ARCHIVE_FOLDER'] = ARCHIVE_FOLDER
app.config['RECOMMENDED'] = RECOMMENDED
app.config['UPLOAD_PASSWORD'] = UPLOAD_PASSWORD

def secure_filename(filename: str) -> str:
    _windows_device_files = ("CON", "AUX", "COM1", "COM2", "COM3", "COM4", "LPT1", "LPT2", "LPT3", "PRN", "NUL")
    
    for sep in os.sep, os.path.altsep:
        if sep:
            filename = filename.replace(sep, " ")
    filename = str("_".join(filename.split())).strip(
        "._"
    )

    if (
        os.name == "nt"
        and filename
        and filename.split(".")[0].upper() in _windows_device_files
    ):
        filename = f"_{filename}"

    return filename

@app.route('/', methods=['GET'])
def home():
    return redirect(url_for('index'))

@app.route('/index/', methods=['GET'])
def index():
    return render_template('index/index.html')

@app.route('/static/css/<filename>', methods=['GET'])
def static_css(filename):
    return send_from_directory(app.config['STATIC_FOLDER']+'/css', filename, as_attachment=True)

@app.route('/static/js/<filename>', methods=['GET'])
def static_js(filename):
    return send_from_directory(app.config['STATIC_FOLDER']+'/js', filename, as_attachment=True)

@app.route('/ajax/file/list/<path:path>', methods=['GET'])
def ajax_file_list(path):
    re.sub(r'\.\./', '', path)
    repr = sorted([path._asdict() for path in Folder(Path(path)).repr()], key=lambda x: x['name'])
    folders = filter(lambda x: True if x['type'] == 'folder' else False, repr)
    files = filter(lambda x: True if x['type'] == 'file' else False, repr)
    return jsonify({'folders': list(folders), 'files': list(files)})

@app.route('/ajax/web/list/', methods=['GET'])
def ajax_list_web():
    return jsonify(webs=app.config['RECOMMENDED'])

@app.route('/ajax/form/file/upload/', methods=['POST'])
def ajax_form_file_upload():
    file = request.files['file']
    filename = request.form['filename']
    password = request.form['password']
    
    if filename.rsplit('.', 1)[-1] not in ALLOWED_EXTENSIONS:
        return jsonify({
            'success': False,
            'error': '不支持的文件格式'
        })
    
    if password != app.config['UPLOAD_PASSWORD']:
        return jsonify({
            'success': False,
            'error': '密码错误'
        })
    
    filename = secure_filename(filename)
    
    file.save(f'{app.config["STORAGE_FOLDER"]}/{filename}')
    return jsonify({
        'success': True,
        'redirect': url_for('list_storage')
    })

@app.route('/storage/', methods=['GET'])
def list_storage():
    return render_template('file_list.html')

@app.route('/storage/upload', methods=['GET'])
def upload():
    return render_template('storage/upload.html')

@app.route('/storage/download/<filename>', methods=['GET'])
def download_storage(filename):
    return send_from_directory(app.config['STORAGE_FOLDER'], filename, as_attachment=True)

@app.route('/archive/', methods=['GET'])
def archive():
    return render_template('file_list.html')

@app.route('/archive/<path:path>', methods=['GET'])
def list_archive(path):
    return render_template('file_list.html')

@app.route('/archive/download/<path:path>', methods=['GET'])
def download_archive(path):
    re.sub(r'\.\./', '', path)
    folder, filename = path.rsplit('/', 1)
    return send_from_directory(f'{app.config["ARCHIVE_FOLDER"]}/{folder}', filename, as_attachment=True)

@app.route('/nav/')
def nav():
    return render_template('nav/nav.html')

if __name__ == "__main__":
    app.run(port=8000)