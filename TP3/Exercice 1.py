class Rectangle :
    """Représente une figure géométrique de type rectangle."""
    def __init__(self, long : float, larg : float):
        """Initialise le rectangle avec une longueur et une largeur."""
        if not isinstance(long, float) :
            raise ValueError("La longueur n'est pas un nombre")
        else : self._longueur = long
        if not isinstance(larg, float) :
            raise ValueError("La largeur n'est pas un nombre")
        else : self._largeur = larg 

    # Setters et Getters

    def longueur_get(self) :
        return self._longueur

    def longueur_set(self, val : float) :
        if not isinstance(val, float) :
            raise ValueError("La longueur n'est pas un nombre")
        else : self._longueur = val

    def largeur_get(self) :
        return self._largeur

    def largeur_set(self, val : float) :
        if not isinstance(val, float) :
            raise ValueError("La largeur n'est pas un nombre")
        else : self._largeur = val

    def perimetre(self) : 
        """Calcule et retourne le périmètre du rectangle."""
        return ((self.longueur_get() * 2) + (self.largeur_get() * 2))

    def aire(self) : 
        """Calcule et retourne l'aire du rectangle."""
        return self.longueur_get() * self.largeur_get()

    def est_carre(self) : 
        return self.largeur_get() == self.longueur_get()

    def le_plus_grand(self, other : object) : 
        """
        Compare ce rectangle avec un autre et retourne celui qui a la plus grande aire.
        Indique une TypeError si 'other' n'est pas un Rectangle.
        """
        if not isinstance(other, Rectangle) :
            raise TypeError ("L'objet passé en paramètre n'est pas un rectangle" )
        else : 
            aire_rect = self.aire()
            aire_other = other.aire()
            if aire_other == aire_rect :
                return self
            elif aire_rect > aire_other  :
                return self
            else :
                return other

    def afficher(self) : 
        """Affiche les propriétés du rectangle selon le modèle de l'énoncé."""
        if self.est_carre() : 
            print(f"Longueur = {self.longueur_get()} - Largeur = {self.largeur_get()} - Perimetre = {self.perimetre()} - Aire = {self.aire() } - C'est un carré ")
        else : print(f"Longueur = {self.longueur_get()} - Largeur = {self.largeur_get()} - Perimetre = {self.perimetre()} - Aire = {self.aire() } - Ce n'est pas un carré ")

def main():
    rect1 = Rectangle(10.0, 5.0)
    rect2 = Rectangle(4.0, 4.0) #c'est un carré
    rect1.afficher()
    rect2.afficher()

    rect2.longueur_set(6.0)
    rect2.largeur_set(3.0) 
    print(f"rect2 est un carré ? {rect2.est_carre()}")

    le_grand = rect1.le_plus_grand(rect2)
    print(f"L'aire de rect1 est {rect1.aire()} et l'aire de rect2 est {rect2.aire()}.")
    print(f"Le plus grand rectangle a une aire de {le_grand.aire()}")

if __name__ == '__main__':
    main()
            