# Ma hoa Playfair: tao ma tran 5x5 tu khoa, ma hoa/giai ma theo quy tach doi ki tu.
# - Ky tu J duoc thay the bang I.
# - Ma tran chua duy nhat 25 ky tu A-Z (bo J), khong co ky tu lap lai.


def _prepare_key(key):
    """Chuan hoa khoa: hoa tat, thay J bang I, loai bo ky tu trung lap, chi keep A-Z."""
    key = key.upper().replace('J', 'I')
    seen = set()
    result = []
    for ch in key:
        if 'A' <= ch <= 'Z' and ch not in seen:
            seen.add(ch)
            result.append(ch)
    return result


def create_matrix(key):
    """Tao ma tran Playfair 5x5 tu khoa.

    Tra ve danh sach 5 danh sach (moi danh sach do dai 5), chua dung du 25 ky tu
    A-Z (bo J), khong co ky tu lap lai.
    """
    key_letters = _prepare_key(key)
    key_set = set(key_letters)
    alphabet = [ch for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if ch != 'J']
    ordered = key_letters + [ch for ch in alphabet if ch not in key_set]

    matrix = []
    row = []
    for ch in ordered:
        row.append(ch)
        if len(row) == 5:
            matrix.append(row)
            row = []
    return matrix


def _find(matrix, ch):
    """Tra ve (hang, cot) cua ky tu ch trong ma tran."""
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if val == ch:
                return r, c
    return None


def _prepare_text(text):
    """Chuan hoa ban van: hoa tat, thay J bang I, bo cac ky tu khong phai A-Z."""
    text = text.upper().replace('J', 'I')
    return ''.join(ch for ch in text if 'A' <= ch <= 'Z')


def _split_pairs(text):
    """Chia van thanh cac doi ki tu.

    - Doi co hai ky tu giong nhau -> chen 'X' giua chung (VD: LL -> LX).
    - Do le cuoi -> them 'X' vao cuoi.
    """
    pairs = []
    i = 0
    n = len(text)
    while i < n:
        if i + 1 >= n:
            pairs.append(text[i] + 'X')
            i += 1
        elif text[i] == text[i + 1]:
            pairs.append(text[i] + 'X')
            i += 1
        else:
            pairs.append(text[i:i + 2])
            i += 2
    return pairs


def _transform_pair(matrix, pair, forward):
    """Ma hoa hoac giai ma mot doi ki tu theo quy tach Playfair.

    forward = True: ma hoa (hang ben phai / cot ben duoi, quay vong).
    forward = False: giai ma (hang ben trai / cot ben tren, quay vong).
    """
    r1, c1 = _find(matrix, pair[0])
    r2, c2 = _find(matrix, pair[1])
    step = 1 if forward else -1
    if r1 == r2:
        # Cung hang -> lay ke tiep o cung hang.
        return matrix[r1][(c1 + step) % 5] + matrix[r2][(c2 + step) % 5]
    if c1 == c2:
        # Cung cot -> lay ke tiep o cung cot.
        return matrix[(r1 + step) % 5][c1] + matrix[(r2 + step) % 5][c2]
    # Khac hang, khac cot -> lay hai goc chéo cung hang.
    return matrix[r1][c2] + matrix[r2][c1]


def encrypt(plain_text, key):
    """Ma hoa ban thong diep bang ma Playfair. Tra ve chuoi hoa."""
    matrix = create_matrix(key)
    text = _prepare_text(plain_text)
    if not text:
        return ''
    return ''.join(_transform_pair(matrix, pair, True)
                   for pair in _split_pairs(text))


def decrypt(cipher_text, key):
    """Giai ma ban ma bang ma Playfair. Tra ve chuoi hoa."""
    matrix = create_matrix(key)
    text = _prepare_text(cipher_text)
    if not text:
        return ''
    return ''.join(_transform_pair(matrix, text[i:i + 2], False)
                   for i in range(0, len(text), 2))
