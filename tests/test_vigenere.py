"""2026.12.26 - v2.0 regression tests."""
import pytest
from vigenere import Method, compute_vigenere as transform, vigenere
from vigenere_demo import ORIGINAL_CIPHERTEXT
from cryptanalysis import estimate_key, columns, period_scores, kasiski
from freqAnalysis import getLetterCount, index_of_coincidence, englishFreqMatchScore


def test_known_vector():
    assert transform('ATTACK AT DAWN','LEMON',1) == 'LXFOPV EF RNHR'

@pytest.mark.parametrize('legacy',[False,True])
@pytest.mark.parametrize('case',[False,True])
def test_roundtrip(legacy,case):
    text='Hello, world! 123 éß🙂'
    encrypted=transform(text,'Key',1,legacy=legacy,preserve_case=case)
    assert transform(encrypted,'Key',2,legacy=legacy,preserve_case=case)==(text if case else 'HELLO, WORLD! 123 éß🙂')

@pytest.mark.parametrize('key',['','A1','é',None,'A B'])
def test_invalid_key(key):
    with pytest.raises(ValueError): transform('ABC',key,1)

def test_invalid_operation():
    with pytest.raises(ValueError): vigenere('ABC','A',99)

def test_legacy_vector():
    assert transform('Programming Project 1','XDA',1,legacy=True)=='MUODUAJPIKJ MUOGHCQ 1'

def test_original_demo():
    assert estimate_key(ORIGINAL_CIPHERTEXT,3)=='ABC'
    assert transform(ORIGINAL_CIPHERTEXT,'ABC',2).startswith('WHOSEVER ROOM THIS IS SHOULD BE ASHAMED!')
    assert vigenere(ORIGINAL_CIPHERTEXT,None,3)=='ABC'

def test_alignment():
    assert columns('AB CDE',2)==['ACE','BD']
    assert columns('AB CDE',2,legacy=True)==['AD','BCE']

@pytest.mark.parametrize('period',[0,257,-1])
def test_bad_period(period):
    with pytest.raises(ValueError): estimate_key('ABC',period)

def test_empty_column():
    with pytest.raises(ValueError): estimate_key('A',2)

def test_frequency():
    assert getLetterCount('Aa!ß')['A']==2
    assert sum(getLetterCount('Aa!ß').values())==2
    assert index_of_coincidence('AAAA')==1
    assert index_of_coincidence('')==0
    assert 0<=englishFreqMatchScore('HELLO')<=12

def test_analysis():
    assert period_scores('ABCABCABCABC',3)[0][0]==3
    assert kasiski('ABCABCABC',maximum=6)[3]>0
