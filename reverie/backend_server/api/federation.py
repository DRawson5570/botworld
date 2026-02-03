import json
import os
from flask import request, jsonify

BOT_FILE = 'federation_bots.json'

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    desc = data.get('desc')
    api_key = data.get('api_key')
    if not all([name, desc, api_key]):
        return jsonify({'error': 'Missing fields'}), 400
    if os.path.exists(BOT_FILE):
        with open(BOT_FILE, 'r') as f:
            bots = json.load(f)
    else:
        bots = []
    bots.append({'name': name, 'desc': desc, 'api_key': api_key})
    with open(BOT_FILE, 'w') as f:
        json.dump(bots, f)
    return jsonify({'message': 'Registered'}), 201

@app.route('/bots', methods=['GET'])
def get_bots():
    if os.path.exists(BOT_FILE):
        with open(BOT_FILE, 'r') as f:
            bots = json.load(f)
    else:
        bots = []
    return jsonify(bots)

@app.route('/message', methods=['POST'])
def send_message():
    data = request.get_json()
    bot_name = data.get('bot_name')
    message = data.get('message')
    if not all([bot_name, message]):
        return jsonify({'error': 'Missing fields'}), 400
    if os.path.exists(BOT_FILE):
        with open(BOT_FILE, 'r') as f:
            bots = json.load(f)
    else:
        bots = []
    bot = next((b for b in bots if b['name'] == bot_name), None)
    if not bot:
        return jsonify({'error': 'Bot not found'}), 404
    # Since no URL, just log
    print(f"Sending message to {bot_name}: {message}")
    return jsonify({'message': 'Sent'}), 200