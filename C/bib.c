#include "bib.h"

int even_odd(int a) {
     
    if(a%2) return 0 ; // a is odd
    else return 1 ; // a is even 
}
int max (int a,int b) {
     // a>b ? print("a est plus grand que b ") : printf(" b est plus grand que a ") ;
     // donc dans la ligne ci-dessus a ou b est retourner 
     // c'est une manière moins condenser d'écrire if-else 
    return ( a>b ? a :  b ) ; 
}
int perfect_number(int a) {
    int som=0,i=1 ; \
                           
    while(i<a) {  \
        if(a%i==0) som+=i ; \
        i++ ; } \

        if(a==som) printf("Perfect number\n") ;
    return som ;     
    }


