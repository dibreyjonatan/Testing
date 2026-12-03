from ctypes import CDLL

bib_fonctions=CDLL("../share/common.so")

assert bib_fonctions.even_odd(3)== 0 

assert bib_fonctions.even_odd(2) == 1

assert bib_fonctions.max(4,10) == 10

assert bib_fonctions.max(7,3)  == 7 

assert bib_fonctions.perfect_number(6) == 6 