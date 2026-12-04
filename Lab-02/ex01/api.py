import os
import sys

# Dam bao co the import goi cipher neu chay tu khac thu muc ex01
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify

from cipher.caesar.caesar_cipher import encrypt, decrypt

app = Flask(__name__)


def _parse_json_body():
    """Tra ve (data_dict, None) neu hop le, hoac (None, (response, 400)) neu loi."""
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict):
        return None, (jsonify({'error': 'Invalid JSON body. Expected a JSON object.'}), 400)
    return data, None


def _parse_text(data, field):
    """Tra ve gia chuoi cua field, hoac None neu field khong phai chuoi."""
    value = data.get(field, '')
    if not isinstance(value, str):
        return None
    return value


def _parse_key(data):
    """Tra ve so nguyen key, hoac None neu key khong hop le."""
    value = data.get('key', 0)
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    data, err = _parse_json_body()
    if err:
        return err
    plain_text = _parse_text(data, 'plain_text')
    if plain_text is None:
        return jsonify({'error': 'plain_text must be a string.'}), 400
    key = _parse_key(data)
    if key is None:
        return jsonify({'error': 'key must be a number.'}), 400
    return jsonify({'encrypted_message': encrypt(plain_text, key)})


@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    data, err = _parse_json_body()
    if err:
        return err
    cipher_text = _parse_text(data, 'cipher_text')
    if cipher_text is None:
        return jsonify({'error': 'cipher_text must be a string.'}), 400
    key = _parse_key(data)
    if key is None:
        return jsonify({'error': 'key must be a number.'}), 400
    return jsonify({'decrypted_message': decrypt(cipher_text, key)})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
