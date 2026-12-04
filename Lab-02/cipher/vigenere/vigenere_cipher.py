# Bang chu cai tieng Anh hoa, duoc su dung de anh xa ki tu <-> chi so (A=0, ..., Z=25)
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def char_to_index(ch):
    """Tra chi so cua ki tu trong bang chu cai (A=0, ..., Z=25)."""
    return ALPHABET.index(ch.upper())


def index_to_char(idx):
    """Tra ki tu tu chi so (lap lai neu vuot qua 25)."""
    return ALPHABET[int(idx) % 26]


def encrypt(plain_text, key):
    """Ma hoa ban thong diep bang ma Vigenere: E_i = (P_i + K_i) mod 26.

    Khoi key duoc lap lai dai voi do dai van ban (chuyen key sang hoa, khong
    phan biet hoa thuong). Giu nguyen hoa thuong cua ki tu trong van ban; ki tu
    khong phai chu cai duoc gi nguyen nguyen va khong tieu thu key.
    """
    key = str(key).upper()
    if not key:
        raise ValueError("Key khong duoc de trong.")
    key_indices = [char_to_index(ch) for ch in key]
    result = []
    ki = 0
    for ch in plain_text:
        if ch.upper() in ALPHABET:
            shift = key_indices[ki % len(key_indices)]
            new_idx = (char_to_index(ch) + shift) % 26
            new_ch = index_to_char(new_idx)
            result.append(new_ch.lower() if ch.islower() else new_ch)
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)


def decrypt(cipher_text, key):
    """Giai ma ban ma Vigenere: D_i = (C_i - K_i) mod 26."""
    key = str(key).upper()
    if not key:
        raise ValueError("Key khong duoc de trong.")
    key_indices = [char_to_index(ch) for ch in key]
    result = []
    ki = 0
    for ch in cipher_text:
        if ch.upper() in ALPHABET:
            shift = key_indices[ki % len(key_indices)]
            new_idx = (char_to_index(ch) - shift) % 26
            new_ch = index_to_char(new_idx)
            result.append(new_ch.lower() if ch.islower() else new_ch)
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)
