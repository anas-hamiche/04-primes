"""Module verifiant la primaute d'un nombre"""

from math import sqrt

#### Fonction secondaire
def isprime(p : int) -> bool:
    """ Retourne la valeur du predicat 'p est un nombre premier'.
    Argument:
    p -- le nombre a verifier"""
    if p < 2:
        return False
    for i in range(2, int(sqrt(p)) + 1):
        if (p % i) == 0:
            return False
    return True

#### Fonction principale
def main():
    """ Fonction affichant les nombres premiers entre 1 et 100 """
    msg = ""
    # vos appels à la fonction secondaire ici
    for n in range(1, 100):
        if isprime(n):
            msg += f"{n}, "
    print(msg)

if __name__ == "__main__":
    main()
