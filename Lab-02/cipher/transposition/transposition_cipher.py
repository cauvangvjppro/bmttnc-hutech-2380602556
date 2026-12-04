# Ma hoa Transposition (doc cot): viet van ban vao ma tran theo hang,
# sau doc tung cot tu tren xuong de tao ban ma.


def _check_key(key):
    """Chuan hoa khoa thanh so nguyen, hoac ngo ValueError neu khong hop le."""
    try:
        key = int(key)
    except (TypeError, ValueError):
        raise ValueError("key phai la so nguyen lon hon hoac bang 2.")
    if key < 2:
        raise ValueError("key phai la so nguyen lon hon hoac bang 2.")
    return key


def encrypt(plain_text, key):
    """Ma hoa ban thong diep bang ma Transposition (doc cot).

    key la so cot (>= 2). Van ban duoc viet vao ma tran theo hang (trai sang,
    tren xuong), o trong duoc dem bang 'X'. Ban ma lay theo tung cot, tu tren
    xuong, tu cot trai sang cot phai.
    """
    key = _check_key(key)
    cols = key
    n = len(plain_text)
    rows = 0 if n == 0 else -(-n // cols)  # chia lay duong

    # Viet van ban vao ma tran theo hang, dem o trong bang 'X'.
    matrix = []
    index = 0
    for _ in range(rows):
        row = []
        for _ in range(cols):
            if index < n:
                row.append(plain_text[index])
            else:
                row.append('X')
            index += 1
        matrix.append(row)

    # Doc tung cot tu tren xuong, tu cot trai sang cot phai.
    cipher = []
    for c in range(cols):
        for r in range(rows):
            cipher.append(matrix[r][c])
    return ''.join(cipher)


def decrypt(cipher_text, key):
    """Giai ma ban ma Transposition (dao nguoc cua encrypt).

    Tra ve van ban (co the chua cac ky tu 'X' dem them o cuoi).
    """
    key = _check_key(key)
    cols = key
    n = len(cipher_text)
    rows = 0 if n == 0 else -(-n // cols)

    # Nap ban ma vao ma tran theo tung cot, tu tren xuong.
    matrix = [['X'] * cols for _ in range(rows)]
    index = 0
    for c in range(cols):
        for r in range(rows):
            if index < n:
                matrix[r][c] = cipher_text[index]
            index += 1

    # Doc lai theo hang de khoi phuc van ban.
    return ''.join(matrix[r][c] for r in range(rows) for c in range(cols))
