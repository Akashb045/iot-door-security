# Simple Flask server to receive images from ESP32-CAM and store them locally
from flask import Flask, request, jsonify
import os, datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload():
    data = request.get_data()
    if not data:
        return jsonify({'status':'error', 'message':'No data'}), 400
    timestamp = datetime.datetime.utcnow().strftime('%Y%m%d_%H%M%S')
    filename = secure_filename(f'esp_{timestamp}.jpg')
    path = os.path.join(UPLOAD_FOLDER, filename)
    with open(path, 'wb') as f:
        f.write(data)
    print(f"Saved image: {path}")
    return jsonify({'status':'ok', 'file': filename}), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'ok'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
