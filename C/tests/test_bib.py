from ctypes import CDLL

bib_fonctions=CDLL("../share/common.so")

assert bib_fonctions.even_odd(3)== 0 

assert bib_fonctions.even_odd(2) == 1 