"""ASCII letter statistics for educational classical cryptography.
2026.12.26 - v2.0: independently rewritten frequency helpers and chi-square.
Historical attribution: original project used Al Sweigart's BSD-attributed
Frequency Finder. Frequency reference values are retained from that version.
"""
from collections import Counter
from string import ascii_uppercase, ascii_letters
LETTERS = ascii_uppercase
ETAOIN = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'
englishLetterFreq = dict(zip(LETTERS, [8.17,1.29,2.78,4.25,12.70,2.23,2.02,6.09,6.97,.15,.77,4.03,2.41,6.75,7.51,1.93,.10,5.99,6.33,9.06,2.76,.98,2.36,.15,1.97,.07]))


def getLetterCount(message: str) -> dict[str, int]:
    counts = Counter(c.upper() for c in message if c in ascii_letters)
    return {c: counts[c] for c in LETTERS}


def getFrequencyOrder(message: str) -> str:
    counts = getLetterCount(message)
    return ''.join(sorted(LETTERS, key=lambda c: (-counts[c], -ETAOIN.index(c))))


def englishFreqMatchScore(message: str) -> int:
    order = getFrequencyOrder(message)
    return len(set(order[:6]) & set(ETAOIN[:6])) + len(set(order[-6:]) & set(ETAOIN[-6:]))


def chi_square(message: str) -> float:
    counts = getLetterCount(message)
    n = sum(counts.values())
    if not n:
        raise ValueError('At least one ASCII letter is required')
    total = sum(englishLetterFreq.values())
    return sum((counts[c] - n*p/total)**2/(n*p/total) for c,p in englishLetterFreq.items())


def index_of_coincidence(message: str) -> float:
    counts = getLetterCount(message)
    n = sum(counts.values())
    return sum(v*(v-1) for v in counts.values())/(n*(n-1)) if n > 1 else 0.0
