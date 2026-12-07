# The Ibaad Trifid Cipher

**Author:** Ibaad  
**Created:** December 2026  
**License:** MIT License  

The **Ibaad Trifid** is a custom classical product cipher that enhances Felix Delastelle’s classic 1902 Trifid cipher. By combining 3×3×3 grid fractionation (transposition) with a modulo-3 digit shift (substitution), it adds an extra layer of confusion and diffusion to standard trigraphic encryption.

---

## How It Works

The cipher uses a **27-character alphabet** (`A–Z` plus `+` for padding) arranged into three **3×3 grids** (Layers 1, 2, and 3) using a secret keyword.

### Encryption Steps
1. **Coordinate Lookup:** Each plaintext letter is converted into a 3-digit coordinate `(Layer, Row, Column)` using digits `1`, `2`, and `3`.
2. **Block Fractionation (Transposition):** Coordinates are written vertically in blocks of a chosen group size (default: `5`) and read back horizontally row by row, regrouping into sets of three.
3. **The Ibaad Shift (Substitution):** Every digit in the scrambled stream is increased by `+1` modulo 3 (`1 → 2`, `2 → 3`, `3 → 1`).
4. **Ciphertext Mapping:** The shifted 3-digit triplets are mapped back into letters using the original 3×3×3 grids.

*(Decryption reverses the process: map letters to coordinates, apply a `-1` modulo-3 shift, write horizontally in rows of the group size, and read vertically.)*

---

## Example Walkthrough

* **Plaintext:** `HOW ARE YOU` (padded to `HOWAREYOU+` for group size 5)
* **Keyword:** `HI`
* **Group Size:** `5`

1. **Vertical Coordinates (Block 1: `HOWAR`):**
   ```text
   H O W A R
   1 2 3 1 2
   1 2 2 1 3
   1 3 2 3 3
   ```
2. **Horizontal Read (Transposed):** `123 121 221 313 233`
3. **After +1 Ibaad Shift:** `231 232 332 121 311`
4. **Ciphertext:** `PQZBS` *(Full message: `PQZBS LHFCH`)*

---

## Usage

Run the Python implementation directly from your terminal:

```bash
python ibaad_trifid.py
```

---

## License

Copyright (c) 2026 Ibaad

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
