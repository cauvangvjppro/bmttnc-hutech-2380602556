from .alphabet import ALPHABET, char_to_index, index_to_char


def _shift_char(ch, key):
    """Dich chuyen mot ki tu theo key (duong = ma hoa, am = giai ma).
    Ki tu khong phai chu cai duoc gi nguyen nguyen; ky hieu dau duoc giu lai."""
    if ch.upper() in ALPHABET:
        new_idx = (char_to_index(ch) + key) % 26
        new_ch = index_to_char(new_idx)
        return new_ch.lower() if ch.islower() else new_ch
    return ch


def encrypt(plain_text, key):
    """Ma hoa ban thong diep bang ma Caesar voi khoi key (so vi tri dich chuyen)."""
    key = int(key)
    return ''.join(_shift_char(ch, key) for ch in plain_text)


def decrypt(cipher_text, key):
    """Giai ma ban ma Caesar voi khoi key."""
    key = int(key)
    return encrypt(cipher_text, -key)
