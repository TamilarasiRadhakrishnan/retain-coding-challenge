from flask import Flask, request, jsonify, redirect
from app.storage import save_url, get_url_data, increment_click
from app.utils import generate_short_code, is_valid_url
from datetime import datetime

app = Flask(__name__)
url_store = {}

@app.route('/')
def health():
    return jsonify({'status': 'Shortener is running'}), 200

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get("url")

    if not is_valid_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400

    short_code = generate_short_code()
    created_at = datetime.utcnow().isoformat()

    save_url(url_store, short_code, original_url, created_at)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 200

@app.route('/<short_code>')
def redirect_url(short_code):
    url_data = get_url_data(url_store, short_code)
    if url_data:
        increment_click(url_store, short_code)
        return redirect(url_data['url'])
    return jsonify({'error': 'Short code not found'}), 404

@app.route('/api/stats/<short_code>')
def stats(short_code):
    url_data = get_url_data(url_store, short_code)
    if url_data:
        return jsonify({
            "url": url_data['url'],
            "clicks": url_data['clicks'],
            "created_at": url_data['created_at']
        }), 200
    return jsonify({'error': 'Short code not found'}), 404
