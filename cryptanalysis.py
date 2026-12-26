"""2026.12.26 - v2.0: educational frequency, IC and Kasiski analysis."""
from collections import Counter
from string import ascii_letters, ascii_uppercase
from freqAnalysis import chi_square, index_of_coincidence
from vigenere import compute_vigenere, Method


def columns(text: str, period: int, *, legacy: bool = False) -> list[str]:
    if not isinstance(period, int) or not 1 <= period <= 256:
        raise ValueError('Period must be between 1 and 256')
    groups = [[] for _ in range(period)]
    pos = 0
    for i,c in enumerate(text):
        if c in ascii_letters:
            groups[(i if legacy else pos) % period].append(c.upper())
            pos += 1
    return [''.join(g) for g in groups]


def estimate_key(text: str, period: int, *, legacy: bool = False) -> str:
    groups = columns(text, period, legacy=legacy)
    if not all(groups):
        raise ValueError('Every key position needs at least one ciphertext letter')
    return ''.join(min(ascii_uppercase, key=lambda k: chi_square(compute_vigenere(g,k,Method.DECRYPT))) for g in groups)


def period_scores(text: str, maximum: int = 20, *, legacy: bool = False) -> list[tuple[int,float]]:
    if not 1 <= maximum <= 256:
        raise ValueError('Maximum period must be between 1 and 256')
    scores = []
    for p in range(1, maximum+1):
        groups = columns(text,p,legacy=legacy)
        if all(len(g)>1 for g in groups):
            scores.append((p, sum(index_of_coincidence(g) for g in groups)/p))
    return sorted(scores,key=lambda x: (-x[1],x[0]))


def kasiski(text: str, size: int = 3, maximum: int = 20) -> dict[int,int]:
    """Count factors of consecutive repeated n-gram distances (standard mode)."""
    if not 3 <= size <= 8 or not 2 <= maximum <= 256:
        raise ValueError('Invalid n-gram size or maximum period')
    letters = ''.join(c.upper() for c in text if c in ascii_letters)
    previous = {}
    factors = Counter()
    for i in range(len(letters)-size+1):
        gram = letters[i:i+size]
        if gram in previous:
            distance = i-previous[gram]
            factors.update(p for p in range(2,maximum+1) if distance%p == 0)
        previous[gram] = i
    return dict(sorted(factors.items(),key=lambda x:(-x[1],x[0])))
