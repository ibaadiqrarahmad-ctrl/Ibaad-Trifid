# The Ibaad Trifid Cipher
# Created by Ibaad (December 2026)
# Licensed under the MIT License - Attribution required

import string

BASE_ALPHABET = string.ascii_uppercase + "+"


def build_keyed_alphabet(keyword: str = "HI") -> str:
    seen = set()
    keyed = []
    for ch in keyword.upper():
        if ch in BASE_ALPHABET and ch not in seen:
            seen.add(ch)
            keyed.append(ch)
    for ch in BASE_ALPHABET:
        if ch not in seen:
            seen.add(ch)
            keyed.append(ch)
    return "".join(keyed)


def build_maps(keyword: str = "HI"):
    alphabet = build_keyed_alphabet(keyword)
    char_to_coord = {}
    coord_to_char = {}
    for idx, ch in enumerate(alphabet):
        layer = (idx // 9) + 1
        rem = idx % 9
        row = (rem // 3) + 1
        col = (rem % 3) + 1
        coord = f"{layer}{row}{col}"
        char_to_coord[ch] = coord
        coord_to_char[coord] = ch
    return char_to_coord, coord_to_char


def shift_digits(digits: str, delta: int) -> str:
    return "".join(str(((int(d) - 1 + delta) % 3) + 1) for d in digits)


def sanitize_text(text: str) -> str:
    return "".join(ch for ch in text.upper() if ch in BASE_ALPHABET)


def encrypt_ibaad_trifid(plaintext: str, keyword: str = "HI", group_size: int = 5) -> str:
    char_to_coord, coord_to_char = build_maps(keyword)
    clean = sanitize_text(plaintext)
    if len(clean) % group_size != 0:
        clean += "+" * (group_size - (len(clean) % group_size))

    ciphertext_blocks = []
    for i in range(0, len(clean), group_size):
        block = clean[i:i + group_size]
        coords = [char_to_coord[ch] for ch in block]
        transposed = "".join(c[r] for r in range(3) for c in coords)
        shifted = shift_digits(transposed, 1)
        enc_block = "".join(
            coord_to_char[shifted[j:j + 3]] for j in range(0, len(shifted), 3)
        )
        ciphertext_blocks.append(enc_block)

    return " ".join(ciphertext_blocks)


def decrypt_ibaad_trifid(ciphertext: str, keyword: str = "HI", group_size: int = 5) -> str:
    char_to_coord, coord_to_char = build_maps(keyword)
    clean = sanitize_text(ciphertext)
    if len(clean) % group_size != 0:
        raise ValueError(f"Ciphertext length ({len(clean)}) must be a multiple of group size ({group_size}).")

    plaintext_blocks = []
    for i in range(0, len(clean), group_size):
        block = clean[i:i + group_size]
        shifted = "".join(char_to_coord[ch] for ch in block)
        transposed = shift_digits(shifted, -1)
        rows = [
            transposed[0:group_size],
            transposed[group_size:2 * group_size],
            transposed[2 * group_size:3 * group_size],
        ]
        dec_block = "".join(
            coord_to_char[f"{rows[0][c]}{rows[1][c]}{rows[2][c]}"]
            for c in range(group_size)
        )
        plaintext_blocks.append(dec_block)

    return "".join(plaintext_blocks)


if __name__ == "__main__":
    sample_plain = "HOW ARE YOU"
    sample_cipher = encrypt_ibaad_trifid(sample_plain, keyword="HI", group_size=5)
    sample_decoded = decrypt_ibaad_trifid(sample_cipher, keyword="HI", group_size=5)
    print(f"Verification: '{sample_plain}' -> '{sample_cipher}' -> '{sample_decoded}'")

    mode = input("\nChoose mode ([E]ncrypt / [D]ecrypt): ").strip().upper()
    kw = input("Keyword (default HI): ").strip() or "HI"
    grp_raw = input("Group size (default 5): ").strip()
    grp = int(grp_raw) if grp_raw.isdigit() and int(grp_raw) > 0 else 5
    msg = input("Enter message: ").strip()

    if mode.startswith("D"):
        print("Decrypted:", decrypt_ibaad_trifid(msg, keyword=kw, group_size=grp))
    else:
        print("Encrypted:", encrypt_ibaad_trifid(msg, keyword=kw, group_size=grp))
