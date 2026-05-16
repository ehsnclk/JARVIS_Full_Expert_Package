import os
import requests
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Static_url_path='' sayesinde /static/index.html yerine doğrudan /index.html çalışır
app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

BOT_TOKEN = '8735687436:AAEYes9uVNYxssVX4r6L7xzM7e2JCIDy5lc'
DEFAULT_CHAT_ID = '1118121663'

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/send', methods=['POST'])
def send_message():
    data = request.json
    message = data.get('message')
    chat_id = data.get('chat_id', DEFAULT_CHAT_ID)
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    
    url = f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage'
    payload = {
        'chat_id': chat_id,
        'text': message,
        'parse_mode': 'Markdown'
    }
    
    try:
        response = requests.post(url, json=payload)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005)
