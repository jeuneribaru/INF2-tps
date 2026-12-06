# PARTIE 1

class StockInsuffisantError(Exception):
    """Levée quand on demande plus d'exemplaires d'un plat qu'il n'en
    reste."""
    pass

class Plat :
    def __init__(self, code : str, nom : str, prix : float | int, stock : int) -> None:
        if not isinstance(code, str) or not isinstance(nom, str) : 
            raise TypeError('Le code ou le nom est invalide')
        self._code = code 
        self._nom = nom 
        self.prix = prix 
        self.stock = stock 

    @property
    def code(self) : 
        return self._code

    @property
    def nom(self) : 
        return self._nom

    @property
    def prix(self) : 
        return self._prix
    @prix.setter
    def prix(self, value) : 
        if not isinstance(value, float) and not isinstance(value, int) :
            raise TypeError("Le prix n'est pas un nombre")
        if value <= 0 : 
            raise ValueError("Le prix est nul ou négatif")
        self._prix = value

    @property
    def stock(self) : 
        return self._prix
    @stock.setter
    def stock(self, value) : 
        if not isinstance(value, int) : 
            raise TypeError("Le stock n'est pas un entier positif ou nul")
        if value < 0 : 
            raise ValueError("Le stock est négatif ")
        self._stock = value

    def retirer(self, quantite : int) : 
        if not isinstance(quantite, int) :
            raise TypeError("La quantité n'est pas un entier")
        if quantite <= 0 :
            raise ValueError("La quantité est négative ou nulle") 
        if self.stock - quantite < 0 :
            raise StockInsuffisantError(f'{self.nom} : {quantite} demandé(s), {self.stock} en stock')
        self.stock -= quantite

    def __str__(self) -> str:
        return f"{self.code} {self.nom} {self.prix} € stock : {self.stock}"

# PARTIE 2
import csv
    
class Carte : 
    _carte = {}

    def ajouter(self, plat) : 
        if not isinstance(plat, Plat) : 
            raise TypeError(f"{plat} n'est pas un plat")
        self._carte[plat.code] = plat

    def __str__(self) -> str:
        s=""
        for code_plat, plat in self._carte.items() : 
            s+=f"{str(plat)}\n"
        return s 

    def __len__(self) -> int:
        return len(self._carte)

    def __contains__(self, code)-> bool:
        if not isinstance(code, str) : 
            raise TypeError('Le code est invalide')
        return (code in self._carte)

    def __getitem__(self, code):
        if not isinstance(code, str) : 
            raise TypeError('Le code est invalide')
        if self.__contains__(code) : 
            return self._carte[code]
        else : raise KeyError("Le plat n'est pas dans la carte")

    @classmethod
    def depuis_csv(cls, chemin) : 
        with open(chemin, 'r', encoding='utf-8', newline='') as f :
            reader = csv.DictReader(f, delimiter=";")
            for ligne in reader :
                valeurs = list(ligne.values())
                plat = Plat(valeurs[0], valeurs[1], float(valeurs[2]), int(valeurs[3]))
                cls._carte[valeurs[0]] = plat 
        return cls #pas sûr que ça soit ça

    def filtrer(self, **criteres) : 
        for critere in criteres :
            if critere not in ("prix_max", "stock_min") :
                raise ValueError(f"Critère inconnu : {critere}")
            #c'est important de refuser un critère inconnu pour ne pas laisser trop de possibilités à l'utilisateur et éviter des erreurs de frappe.
        plats = []
        for critere,value in criteres.items() :
            if critere == "prix_max" :
                for plat in self._carte.values() :
                    if plat.prix <= value : 
                        plats.append(plat)
            if critere == "stock_min" :
                for plat in self._carte.values() :
                    if plat.stock >= value :
                        plats.append(plat)
        return plats #je ne sais pas si on doit prendre en compte plusieurs critères en même temps ou si on peut juste filtrer sur un critère à la fois.
                    #pas sûr que ça soit ça
        

# PARTIE 4 (je l'ai mise avant car il fallait définir trace avant de l'utiliser)
from datetime import * #probleme ?

def trace(fonction) : 
    def wrapper(*args, **kwargs) : 
        with open("trace.txt", 'a', encoding="utf-8") as f :
            try : 
                f.write(f"{datetime.now():%H:%M:%S} ajouter : OK \n")
            except (ValueError, TypeError) as e :
                f.write(f"{datetime.now():%H:%M:%S} ajouter : ECHEC, {e}\n")
        resultat = fonction(*args, **kwargs)
        return resultat
    return wrapper


# PARTIE 3
import os

class Commande : 
    def __init__(self, numero : int, client : str, lignes : list[tuple[Plat, int]]) -> None:
        if not isinstance(numero, int) or numero <= 0 : 
            raise ValueError("Le numéro de commande est invalide")
        if not isinstance(client, str) : 
            raise ValueError("Le nom du client est invalide")
        if not isinstance(lignes, list) : 
            raise TypeError("Les lignes de commande sont invalides")
        self._numero = numero
        self._client = client
        self._lignes = lignes

    @property
    def numero(self) :
        return self._numero

    @property
    def client(self) : 
        return self._client

    @property
    def lignes(self) : 
        return self._lignes.copy()

    @trace
    def ajouter(self, plat : Plat, quantite : int) : 
        if not isinstance(plat, Plat) : 
            raise TypeError("Le plat n'est pas un plat")
        if not isinstance(quantite, int) or quantite <= 0 : 
            raise ValueError("La quantité est invalide")
        plat.retirer(quantite)
        self._lignes.append((plat, quantite))
        #l'odre des opérations est important car si on ajoute la ligne avant de retirer le stock on peut se retrouver avec un stock négatif.
        
    @property
    def total(self) : 
        l = [tup[1] for tup in self.lignes]
        return sum(l)

    @property
    def est_vide(self) : 
        return (len(self.lignes) == 0)

    def ticket(self):
        s = f"======= FOOD TRUCK INF2 =======\n"
        s += f"Commande numéro {self.numero:03d} - {self.client}\n"
        for tup in self.lignes:
            s += (
                f" {tup[1]} x {tup[0].nom} "
                f"{tup[0].prix * tup[1]:>6.2f}\n"
            )
        s += "-------------------------------"
        s += f"TOTAL {self.total:>6.2f}"

        return s

    @trace
    def ecrire_ticket(self, dossier) : 
        os.makedirs(os.path.join(dossier), exist_ok=True )
        with open(f"ticket_{self.numero}", 'w', encoding="utf-8") as f :
            f.write(self.ticket())






