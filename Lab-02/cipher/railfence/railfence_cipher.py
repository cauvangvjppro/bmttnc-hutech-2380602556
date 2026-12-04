# Ma hoa Rail Fence (Zig-zag): viet cac ki tu theo moc zigzag tren so hang
# cho truoc, sau do doc cac hang tu tren xuong de tao ban ma.


def _rail_pattern(length, rails):
    """Tra ve danh sach chi so hang (rail) cua tung vi tri theo moc zigzag.

    Vi rails = 3 voi length = 11 tra ve: [0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 2].
    """
    if rails <= 1:
        return [0] * length
    pattern = []
    rail = 0
    step = 1
    for _ in range(length):
        pattern.append(rail)
        if rail == 0:
            step = 1
        elif rail == rails - 1:
            step = -1
        rail += step
    return pattern


def encrypt(plain_text, rails):
    """Ma hoa ban thong diep bang ma Rail Fence voi so hang la rails.

    Cac ky tu khong phai chu cai (khoang trang, dau cau) duoc gi nguyen nguyen
    o vi tri cua chung. rails == 1 tra ve van ban goc khong thay doi.
    """
    rails = int(rails)
    if rails < 1:
        raise ValueError("rails phai la so nguyen lon hon hoac bang 1.")
    if rails == 1:
        return plain_text
    pattern = _rail_pattern(len(plain_text), rails)
    fence = [[] for _ in range(rails)]
    for ch, rail in zip(plain_text, pattern):
        fence[rail].append(ch)
    return ''.join(''.join(row) for row in fence)


def decrypt(cipher_text, rails):
    """Giai ma ban ma Rail Fence voi so hang la rails.

    Khôi phuc lai van ban goc tu ban ma da duoc doc theo tung hang.
    """
    rails = int(rails)
    if rails < 1:
        raise ValueError("rails phai la so nguyen lon hon hoac bang 1.")
    if rails == 1:
        return cipher_text
    length = len(cipher_text)
    pattern = _rail_pattern(length, rails)
    # Dem so ky tu cua moi hang trong ban ma (doc tu tren xuong).
    rail_counts = [0] * rails
    for rail in pattern:
        rail_counts[rail] += 1
    # Chia ban ma thanh cac doan, tung doan ung voi mot hang.
    fence = []
    index = 0
    for count in rail_counts:
        fence.append(list(cipher_text[index:index + count]))
        index += count
    # Doc lai theo moc zigzag de lay van ban goc.
    rail_indices = [0] * rails
    result = []
    for rail in pattern:
        result.append(fence[rail][rail_indices[rail]])
        rail_indices[rail] += 1
    return ''.join(result)
