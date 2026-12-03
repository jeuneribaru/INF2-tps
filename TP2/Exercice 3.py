
def cache(f) :
    dictionnaire = {}
    def wrapper(param) :
        if param in dictionnaire :
            return dictionnaire[param]
        else :
            dictionnaire[param] = f(param)
            return dictionnaire[param]
    return wrapper

def fibonnaci_recursif(n : int)-> int:
    """
    Fonction récursive qui renvoie le résultat de la suite de fibonnaci pour n
    :param n: int : nombre n pour la suite
    :return : int : résultat de la suite de fibonnaci pour n 

    """
    if n==0 : 
        return 0
    elif n == 1 :
        return 1
    else : return fibonnaci_recursif(n-1) + fibonnaci_recursif(n-2)

"""print(fibonnaci_recursif(5))
print(fibonnaci_recursif(7))"""

from timeit import timeit

print(timeit('fibonnaci_recursif(35)', globals=globals(), number=1))
"""print(timeit('fibonnaci_recursif(36)', globals=globals(), number=1))"""

def fibonnaci_iteratif(n : int) -> int : 
    """
    Fonction qui renvoie le résultat de la suite de Fibonnaci pour n de manière itérative 
    :param n: int : nombre n pour la suite 
    :return z : int : résultat de la suite de fibonnaci pour n  (somme de fibonnaci(n-1) et fibonnaci(n-2))
    """
    x = 0
    y = 1
    z=x+y
    nbdoperations = 0
    while (nbdoperations!=n-1):
        z =x+y
        x =y
        y =z
        nbdoperations += 1
    return z

#print(fibonnaci_iteratif(5))
#print(fibonnaci_iteratif(7))

#print(timeit('fibonnaci_iteratif(35)', globals=globals(), number=1))
#print(timeit('fibonnaci_iteratif(36)', globals=globals(), number=1))

@cache
def fibonnaci_cache(n : int)-> int:
    """
    Fonction récursive qui renvoie le résultat de la suite de fibonnaci pour n
    :param n: int : nombre n pour la suite
    :return : int : résultat de la suite de fibonnaci pour n 

    """
    if n==0 : 
        return 0
    elif n == 1 :
        return 1
    else : return fibonnaci_cache(n-1) + fibonnaci_cache(n-2)

print(fibonnaci_cache(35))
print(timeit('fibonnaci_recursif(10)', globals=globals(), number=1))
print(timeit('fibonnaci_recursif(70)', globals=globals(), number=1))
print(timeit('fibonnaci_iteratif(10)', globals=globals(), number=1))
print(timeit('fibonnaci_iteratif(70)', globals=globals(), number=1))
print(timeit('fibonnaci_cache(10)', globals=globals(), number=1))
print(timeit('fibonnaci_cache(70)', globals=globals(), number=1))