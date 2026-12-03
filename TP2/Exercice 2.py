from time import sleep

def cache(f) :
    dictionnaire = {}
    def wrapper(param) :
        if param in dictionnaire :
            return dictionnaire[param]
        else :
            dictionnaire[param] = f(param)
            return dictionnaire[param]
    return wrapper

@cache
def fonction_lente(n : int) -> int :
    """
    Fonction lente qui calcule le double d'un nombre "n" en n*2 secondes
    :param n: int : nombre à doubler
    :return valeur: int : nombre doublé
    """ 
    valeur = 0
    for i in range(n*2):
        valeur += 1
        sleep(1)
    return valeur 

#test
print(fonction_lente(3))
print(fonction_lente(2))
print(fonction_lente(3))