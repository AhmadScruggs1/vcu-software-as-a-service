from flask import Flask, request, jsonify
import random

app = Flask(__name__)

@app.route('/shuffle', methods=['POST'])
def shuffle():
    data = request.get_json()
    if not data or 'data' not in data:
        return jsonify({'error': 'Missing "data" key in the response.'}), 400
    
    original_list = data['data']

    if not isinstance(original_list, list) or not all(isinstance(i, int) for i in original_list):
        return jsonify({'error': 'The "data" key must be a list of integers.'}), 400
    
    shuffled_list = original_list.copy()
    random.shuffle(shuffled_list)

    return jsonify({
        'original list': original_list,
        'shuffled list': shuffled_list
    }), 200

@app.route('/health', methods=['GET'])
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)