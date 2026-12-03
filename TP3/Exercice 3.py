from random import randint

class Pokemon : 
    """Représente un Pokémon"""
    def __init__(self, nom : str, pv : int, atk : int) -> None:
        """Initialise le Pokémon avec son nom, ses pv et ses points de dégats """
        if isinstance(nom,str) :
            self._nom = nom
        else : raise TypeError("Le nom n'est pas un nom valide")
        if isinstance(pv, int) :
            if pv >= 0 :
                self._pv = pv
            else : raise ValueError("Le Pokémon ne peut pas avoir de pv négatifs")
        else : raise TypeError("Le nombre de pv n'est pas un entier")
        if isinstance(atk, int) :
            if atk > 0 :
                self._atk = atk
            else : raise ValueError("Le Pokémon ne peut pas avoir de points attaque négatifs")
        else : raise TypeError("Le nombre de points attaque n'est pas un entier")

    @property
    def nom(self) : 
        return self._nom

    @property
    def pv(self) : 
        return self._pv

    @property
    def atk(self) :
        return self._atk

    #on ne peut en théorie pas changer le nom d'un pokemon ni son nombre de points attaque

    @pv.setter
    def pv(self, nouveau_nombre_pv) :
        if isinstance(nouveau_nombre_pv, int) or isinstance(nouveau_nombre_pv, float) :
            if nouveau_nombre_pv >= 0 :
                self._pv = nouveau_nombre_pv
            else : raise ValueError("Le Pokémon ne peut pas avoir de pv négatifs")
        else : raise TypeError("Le nombre de pv n'est pas un nombre")

    def est_ko(self) :
        """Renvoie True si le pokémon est ko (ses pv sont à 0) et inversement"""
        return self.pv == 0 

    def attaquer(self, autre : object) :
        """Le Pokémon attaque l'autre pokemon mis en paramètre d'une valeur aléatoire entre 0 et atk (inclus)"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            attaque_random = randint(0, self.atk)
            if autre.pv - attaque_random < 0 :
                autre.pv = 0 
            else : autre.pv = autre.pv - attaque_random

    def combattre(self, autre : object) :
        """commencer un combat entre le pokémon et le pokémon mis en paramètre"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            print("Le combat commence")
            print(self)
            print(autre)
            tours = 0
            while (not self.est_ko()) and (not autre.est_ko()) :
                tours+= 1
                print(f"--- Tour {tours} ")
                self.attaquer(autre) 
                if not autre.est_ko() :
                    autre.attaquer(self)

                print(self)
                print(autre)
            if self.est_ko() :
                print(f"Le combat est terminé, le gagnant est {autre.nom} et il lui reste {autre.pv} PV")
                return autre, tours
            else : 
                print(f"Le combat est terminé, le gagnant est {self.nom} et il lui reste {self.pv} PV")
                return self, tours

    def __str__(self) -> str:
        """affichage détaillé des caractéristiques du pokémon"""
        return f'Pokémon {self.nom} --- PV = {self.pv} --- Pts Attaque = {self.atk}'

class PokemonNormal(Pokemon) :
    """représente un pokémon Normal (classe héritée de Pokémon)"""
    def __init__(self, nom: str, pv: int, atk: int) -> None:
        super().__init__(nom, pv, atk)

    def __str__(self) -> str:
        return super().__str__() + " --- Type : Normal"

    def calc_multiplicateur(self, autre) :
        """renvoie le multiplicateur d'attaque d'un pokémon sur un autre pokémon mis en paramètre"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un pokémon")
        else : 
            return 1

    def attaquer(self, autre: object):
        """Changement de comportement de la fonction attaquer de la classe pokémon :
          Le Pokémon attaque l'autre pokemon mis en paramètre d'une valeur aléatoire entre 0 et atk (inclus) en prenant en compte les multiplicateurs te type"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            attaque_random =  randint(0, self.atk) * self.calc_multiplicateur(autre)
            if autre.pv - attaque_random < 0 :
                autre.pv = 0 
            else : autre.pv = autre.pv - attaque_random

class PokemonFeu(Pokemon) :
    """représente un pokémon Feu (classe héritée de Pokémon)"""
    def __init__(self, nom: str, pv: int, atk: int) -> None:
        super().__init__(nom, pv, atk)

    def __str__(self) -> str:
        return super().__str__() + " --- Type : Feu"

    def calc_multiplicateur(self, autre) :
        """renvoie le multiplicateur d'attaque d'un pokémon sur un autre pokémon mis en paramètre"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un pokémon")
        elif isinstance(autre, PokemonEau) or isinstance(autre, PokemonFeu) :
            return 0.5
        elif isinstance(autre, PokemonPlante) :
            return 2
        else : return 1

    def attaquer(self, autre: object):
        """Changement de comportement de la fonction attaquer de la classe pokémon :
                  Le Pokémon attaque l'autre pokemon mis en paramètre d'une valeur aléatoire entre 0 et atk (inclus) en prenant en compte les multiplicateurs te type"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            attaque_random =  randint(0, self.atk) * self.calc_multiplicateur(autre)
            print(f"Attaque de {self.nom} vers {autre.nom} de {attaque_random} Pts attaque ")
            if autre.pv - attaque_random < 0 :
                autre.pv = 0 
            else : autre.pv = autre.pv - attaque_random

class PokemonEau(Pokemon) :
    """représente un pokémon Eau (classe héritée de Pokémon)"""
    def __init__(self, nom: str, pv: int, atk: int) -> None:
        super().__init__(nom, pv, atk)

    def __str__(self) -> str:
        return super().__str__() + " --- Type : Eau"

    def calc_multiplicateur(self, autre) :
        """renvoie le multiplicateur d'attaque d'un pokémon sur un autre pokémon mis en paramètre"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un pokémon")
        elif isinstance(autre, PokemonEau) or isinstance(autre, PokemonPlante) :
            return 0.5
        elif isinstance(autre, PokemonFeu) :
            return 2
        else : return 1

    def attaquer(self, autre: object):
        """Changement de comportement de la fonction attaquer de la classe pokémon :
                  Le Pokémon attaque l'autre pokemon mis en paramètre d'une valeur aléatoire entre 0 et atk (inclus) en prenant en compte les multiplicateurs te type"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            attaque_random =  randint(0, self.atk) * self.calc_multiplicateur(autre)
            if autre.pv - attaque_random < 0 :
                autre.pv = 0 
            else : autre.pv = autre.pv - attaque_random

class PokemonPlante(Pokemon) :
    """représente un pokémon Plante (classe héritée de Pokémon)"""
    def __init__(self, nom: str, pv: int, atk: int) -> None:
        super().__init__(nom, pv, atk)

    def __str__(self) -> str:
        return super().__str__() + " --- Type : Plante"

    def calc_multiplicateur(self, autre) :
        """renvoie le multiplicateur d'attaque d'un pokémon sur un autre pokémon mis en paramètre"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un pokémon")
        elif isinstance(autre, PokemonPlante) or isinstance(autre, PokemonFeu) :
            return 0.5
        elif isinstance(autre, PokemonEau) :
            return 2
        else : return 1

    def attaquer(self, autre: object):
        """Changement de comportement de la fonction attaquer de la classe pokémon :
                  Le Pokémon attaque l'autre pokemon mis en paramètre d'une valeur aléatoire entre 0 et atk (inclus) en prenant en compte les multiplicateurs te type"""
        if not isinstance(autre, Pokemon) :
            raise TypeError("L'autre pokémon n'est pas un objet de type pokémon")
        else : 
            attaque_random =  randint(0, self.atk) * self.calc_multiplicateur(autre)
            if autre.pv - attaque_random < 0 :
                autre.pv = 0 
            else : autre.pv = autre.pv - attaque_random

def main():
    
    normal = PokemonNormal("Rattata", 100, 20)
    feu = PokemonFeu("Salamèche", 100, 20)
    eau = PokemonEau("Carapuce", 100, 20)
    plante = PokemonPlante("Bulbizarre", 100, 20)

    gagnant, tours = normal.combattre(feu)
    gagnant2, tours2 = plante.combattre(eau)


if __name__ == '__main__':
    main()