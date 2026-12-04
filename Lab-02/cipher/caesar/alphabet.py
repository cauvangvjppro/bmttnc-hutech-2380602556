# Bang chu cai tieng Anh co hoa, duoc su dung de anh xa ki tu <-> chi so (A=0, ..., Z=25)
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def char_to_index(ch):
    """Tra chi so cua ki tu trong bang chu cai (A=0, ..., Z=25)."""
    return ALPHABET.index(ch.upper())


def index_to_char(idx):
    """Tra ki tu tu chi so (lap lai neu vuot qua 25)."""
    return ALPHABET[int(idx) % 26]
