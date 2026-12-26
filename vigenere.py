#!/usr/bin/env python3
# -------------------------------------------------------------------------------------------------
# Encrypt, Decrypt, Crack,
# -------------------------------------------------------------------------------------------------
# Copyright (c) 2020 Bernard Avenatti and/or its affiliates.  All rights reserved.
# Permission is hereby granted, free of charge, to any person obtaining a copy of this software 
# and associated documentation files (the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify, merge, publish, distribute, 
# sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is 
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all copies or 
# substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT 
# NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND 
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, 
# DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, 
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
# -------------------------------------------------------------------------------------------------
# 2026.12.26 - v2.0: validate inputs, standard/legacy alignment, typed API,
# return recovered keys, configurable period, and explicit operation errors.
"""Educational Vigenere cipher; not suitable for protecting real data."""
from enum import IntEnum
from string import ascii_uppercase, ascii_letters

__version__ = '2.0.0'
alphabet = ascii_uppercase

class Method(IntEnum):
    ENCRYPT = 1
    DECRYPT = 2
    CRACK = 3


def compute_vigenere(t: str, k: str, m: Method, *, legacy: bool = False,
                     preserve_case: bool = False) -> str:
    """Transform ASCII letters; standard alignment skips other characters."""
    m = Method(m)
    if m not in (Method.ENCRYPT, Method.DECRYPT):
        raise ValueError('Expected ENCRYPT or DECRYPT')
    if not isinstance(t, str):
        raise TypeError('Text must be a string')
    if not isinstance(k, str) or not k or any(c not in ascii_letters for c in k):
        raise ValueError('Key must contain one or more ASCII letters only')
    shifts = [ord(c) - 65 for c in k.upper()]
    result = []
    pos = 0
    for i, c in enumerate(t):
        if c not in ascii_letters:
            result.append(c)
            continue
        shift = shifts[(i if legacy else pos) % len(shifts)]
        if m == Method.DECRYPT:
            shift = -shift
        base = 97 if preserve_case and c.islower() else 65
        result.append(chr(base + (ord(c.upper()) - 65 + shift) % 26))
        pos += 1
    return ''.join(result)


def crack_vigenere_key(t: str, n: int, *, legacy: bool = False) -> str:
    """Estimate a key of known length using English letter frequencies."""
    from cryptanalysis import estimate_key
    return estimate_key(t, n, legacy=legacy)


def vigenere(t: str, k: str | None, m: Method, *, key_length: int = 3,
             legacy: bool = False, preserve_case: bool = False) -> str:
    """Dispatch an operation; CRACK returns an estimated key, not plaintext."""
    m = Method(m)
    if m == Method.CRACK:
        return crack_vigenere_key(t, key_length, legacy=legacy)
    return compute_vigenere(t, k, m, legacy=legacy, preserve_case=preserve_case)
