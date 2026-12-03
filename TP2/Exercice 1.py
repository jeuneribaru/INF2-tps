def nb_maj(password : str) -> int : 
    """
    fonction qui renvoie le nombre de caractères majuscules d'un string
    :param password: string
    :return: nombre: int
    """
    nombre=0
    for lettre in password :
        if lettre.isupper() :
            nombre+=1
    return nombre



def nb_min(password : str) -> int:
    """
    fonction qui renvoie le nombre de caractères minuscules d'un string
    :param password: string
    :return: nombre: int
    """
    nombre=0
    for lettre in password :
        if lettre.islower() :
            nombre+=1
    return nombre



def nb_non_alpha(password : str) -> int :
   """
    fonction qui renvoie le nombre de caractères non alphabetiques d'un string
    :param password: string
    :return: nombre: int
    """
   nombre = 0
   for lettre in password :
      if not lettre.isalpha() :
         nombre += 1
   return nombre



def long_min(password : str) -> int :
    """
    fonction qui retourne la longueur de la plus longue séquence de lettres minuscules.
    :param password: string
    :return: nombre: int
    """
    nombre = 0
    record = 0
    for lettre in password : 
        if lettre.islower() :
         nombre += 1
         if nombre>record:
                record = nombre
        else : 
           nombre = 0 
    return record 

def long_maj(password : str) -> int :
    """
    fonction qui retourne la longueur de la plus longue séquence de lettres majuscules.
    :param password: string
    :return: nombre: int
    """
    nombre = 0
    record = 0
    for lettre in password : 
        if lettre.isupper() :
         nombre += 1
         if nombre>record:
                record = nombre
        else : 
           nombre = 0 
    return record 

def score(password : str) -> int : 
    """
    fonction qui retourne le score du mot de passe
    :param password: string
    :return: scoreint: int 
    """
    scoreint = len(password) * 4 
    scoreint += (len(password) - nb_maj(password))*2
    scoreint += (len(password) - nb_min(password))*3
    scoreint += nb_non_alpha(password) * 5
    scoreint -= long_min(password) * 2
    scoreint -= long_maj(password) *3
    return scoreint

print(score('123456'))

def main():
    password = input('Entrez un mot de passe :')
    if score(password) < 20 : 
        print('Très faible')
    elif score(password) < 40 : 
        print("Faible")
    elif score(password) < 80 :
        print("Fort")
    else : print("Très fort")
    
if __name__ == '__main__':
    main()