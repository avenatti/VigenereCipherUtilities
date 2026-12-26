"""2026.12.26 - v2.0 statistical and CLI integration checks."""
from vigenere import compute_vigenere, Method
from cryptanalysis import estimate_key
from cli import main

TEXT = ('The quick brown fox jumps over the lazy dog. This educational example '
        'demonstrates the statistical properties of ordinary English text. '
        'The letters in a long message provide evidence about the original language. ')*30

def test_legacy_estimate():
    cipher=compute_vigenere(TEXT,'DOG',Method.ENCRYPT,legacy=True)
    assert estimate_key(cipher,3,legacy=True)=='DOG'

def test_standard_estimate():
    cipher=compute_vigenere(TEXT,'DOG',Method.ENCRYPT)
    assert estimate_key(cipher,3)=='DOG'

def test_analysis_cli(capsys):
    main(['analyze','--text','ABCABCABCABC','--maximum','3'])
    assert 'Kasiski factor counts' in capsys.readouterr().out

def test_frequency_cli(capsys):
    main(['frequency','--text','AAAA'])
    assert 'A      4' in capsys.readouterr().out
