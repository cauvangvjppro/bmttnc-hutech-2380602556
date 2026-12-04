import os
import sys

# Dam bao co the import goi cipher neu chay app.py tu thu muc Lab-02
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request

from cipher.caesar.caesar_cipher import encrypt, decrypt

app = Flask(__name__)


@app.route('/')
def index():
    """Trang chu voi menu chon chuc nang."""
    return render_template('index.html')


@app.route('/caesar', methods=['GET', 'POST'])
def caesar():
    """Trang ma hoa/giai ma Caesar."""
    text = ''
    key = 0
    action = 'encrypt'
    result = None

    if request.method == 'POST':
        text = request.form.get('text', '')
        action = request.form.get('action', 'encrypt')
        try:
            key = int(request.form.get('key', '0'))
        except (TypeError, ValueError):
            key = 0

        if action == 'decrypt':
            result = decrypt(text, key)
        else:
            result = encrypt(text, key)

    return render_template(
        'caesar.html',
        text=text,
        key=key,
        action=action,
        result=result,
    )


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5050, debug=True)
