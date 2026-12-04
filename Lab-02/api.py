import os
import sys

# Dam bao co the import goi cipher neu chay tu khac thu muc ex01
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify

from cipher.caesar.caesar_cipher import encrypt, decrypt
from cipher.vigenere import vigenere_cipher
from cipher.railfence.railfence_cipher import encrypt as railfence_encrypt, decrypt as railfence_decrypt
from cipher.playfair.playfair_cipher import create_matrix, encrypt as pf_encrypt, decrypt as pf_decrypt
from cipher.transposition.transposition_cipher import encrypt as tr_encrypt, decrypt as tr_decrypt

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


def _parse_key_vigenere(data):
    """Tra ve chuoi key (hoa), hoac None neu key khong hop le.
    Key chi duoc chua ki tu cai A-Z (khong so, khong ky tu dac biet)."""
    value = data.get('key', '')
    if not isinstance(value, str):
        try:
            value = str(value)
        except (TypeError, ValueError):
            return None
    if value == '':
        return None
    if not value.isalpha():
        return None
    return value.upper()


def _parse_key_playfair(data):
    """Tra ve chuoi key Playfair (hoa), hoac None neu key khong hop le.
    Key phai la chuoi khong rong chi chua ki tu A-Z."""
    value = data.get('key', '')
    if not isinstance(value, str):
        return None
    value = value.upper()
    if value == '':
        return None
    if not all('A' <= ch <= 'Z' for ch in value):
        return None
    return value


def _parse_key_transposition(data):
    """Tra ve key Transposition (so nguyen >= 2), hoac None neu khong hop le.
    Chap nhan so nguyen, hoac float co gia tri nguyen (vi du 2.0), tu choi float thuc (vi du 2.5)."""
    value = data.get('key', 0)
    if isinstance(value, bool):
        return None
    if isinstance(value, float):
        if not value.is_integer():
            return None
        value = int(value)
    try:
        key = int(value)
    except (TypeError, ValueError):
        return None
    if key < 2:
        return None
    return key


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


@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    data, err = _parse_json_body()
    if err:
        return err
    plain_text = _parse_text(data, 'plain_text')
    if plain_text is None:
        return jsonify({'error': 'plain_text must be a string.'}), 400
    key = _parse_key_vigenere(data)
    if key is None:
        return jsonify({'error': 'key must be a non-empty string with only letters A-Z.'}), 400
    try:
        return jsonify({'encrypted_message': vigenere_cipher.encrypt(plain_text, key)})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    data, err = _parse_json_body()
    if err:
        return err
    cipher_text = _parse_text(data, 'cipher_text')
    if cipher_text is None:
        return jsonify({'error': 'cipher_text must be a string.'}), 400
    key = _parse_key_vigenere(data)
    if key is None:
        return jsonify({'error': 'key must be a non-empty string with only letters A-Z.'}), 400
    try:
        return jsonify({'decrypted_message': vigenere_cipher.decrypt(cipher_text, key)})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    plain_text = _parse_text(data, 'plain_text')
    if plain_text is None:
        return jsonify({'error': 'plain_text must be a string.'}), 400
    key = _parse_key(data)
    if key is None or key < 1:
        return jsonify({'error': 'key must be an integer >= 1.'}), 400
    return jsonify({'encrypted_message': railfence_encrypt(plain_text, key)})


@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    cipher_text = _parse_text(data, 'cipher_text')
    if cipher_text is None:
        return jsonify({'error': 'cipher_text must be a string.'}), 400
    key = _parse_key(data)
    if key is None or key < 1:
        return jsonify({'error': 'key must be an integer >= 1.'}), 400
    return jsonify({'decrypted_message': railfence_decrypt(cipher_text, key)})


@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
    data, err = _parse_json_body()
    if err:
        return err
    key = _parse_key_playfair(data)
    if key is None:
        return jsonify({'error': 'key must be a non-empty string with only letters A-Z.'}), 400
    try:
        return jsonify({'matrix': create_matrix(key)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    plain_text = _parse_text(data, 'plain_text')
    if plain_text is None:
        return jsonify({'error': 'plain_text must be a string.'}), 400
    key = _parse_key_playfair(data)
    if key is None:
        return jsonify({'error': 'key must be a non-empty string with only letters A-Z.'}), 400
    try:
        return jsonify({'encrypted_message': pf_encrypt(plain_text, key)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    cipher_text = _parse_text(data, 'cipher_text')
    if cipher_text is None:
        return jsonify({'error': 'cipher_text must be a string.'}), 400
    key = _parse_key_playfair(data)
    if key is None:
        return jsonify({'error': 'key must be a non-empty string with only letters A-Z.'}), 400
    try:
        return jsonify({'decrypted_message': pf_decrypt(cipher_text, key)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/transposition/encrypt', methods=['POST'])
def transposition_encrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    plain_text = _parse_text(data, 'plain_text')
    if plain_text is None:
        return jsonify({'error': 'plain_text must be a string.'}), 400
    key = _parse_key_transposition(data)
    if key is None:
        return jsonify({'error': 'key must be an integer >= 2.'}), 400
    try:
        return jsonify({'encrypted_message': tr_encrypt(plain_text, key)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/transposition/decrypt', methods=['POST'])
def transposition_decrypt_route():
    data, err = _parse_json_body()
    if err:
        return err
    cipher_text = _parse_text(data, 'cipher_text')
    if cipher_text is None:
        return jsonify({'error': 'cipher_text must be a string.'}), 400
    key = _parse_key_transposition(data)
    if key is None:
        return jsonify({'error': 'key must be an integer >= 2.'}), 400
    try:
        return jsonify({'decrypted_message': tr_decrypt(cipher_text, key)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
