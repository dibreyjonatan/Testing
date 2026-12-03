from ctypes import CDLL
import pytest

@pytest.fixture 
def bib_fonctions():
    yield CDLL("../share/common.so")

def test_even(bib_fonctions) :
    assert bib_fonctions.even_odd(3)== 0 
    assert bib_fonctions.even_odd(2) == 1
def test_max(bib_fonctions) :

    assert bib_fonctions.max(4,10) == 10

    assert bib_fonctions.max(7,3)  == 7 

@pytest.mark.parametrize("n,e", [(6, 720), (1, 1), (-42, 1)])
def test_fact(bib_fonctions, n, e):
    assert bib_fonctions.max(n,e) == e

@pytest.mark.parametrize("n,e", [(6,6),(28,28)])
def test_perfect(bib_fonctions,n,e) :
    assert bib_fonctions.perfect_number(n) == e 
"""
from ctypes import CDLL

bib_fonctions=CDLL("../share/common.so")

assert bib_fonctions.even_odd(3)== 0 

assert bib_fonctions.even_odd(2) == 1

assert bib_fonctions.max(4,10) == 10

assert bib_fonctions.max(7,3)  == 7 

assert bib_fonctions.perfect_number(6) == 6 

"""