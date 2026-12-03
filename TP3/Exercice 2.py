class PoupeeRusse:
    "représente une poupée russe"
    def __init__(self, nom:str, taille:int):
        """Initialise la poupée russe avec un nom, et une taille 
        Par défaut, elle est fermée et elle n'est dans aucune autre poupée. Elle ne contient aussi aucune autre poupée"""
        self.__nom=nom
        self.__taille=taille
        self.__est_ouverte = False
        self.__dans = None
        self.__contient = None

    # EX02
    @property
    def nom(self):
        return self.__nom

    @property
    def taille(self):
        return self.__taille

    @property
    def est_ouverte(self):
        return self.__est_ouverte

    @property
    def dans(self):
        return self.__dans

    @property
    def contient(self):
        return self.__contient

    # EX03
    #pas besoin de changer le nom eet la taille des poupées donc pas de setters pour ces variables

    @est_ouverte.setter
    def est_ouverte(self, ouinon: bool):
        self.__est_ouverte = ouinon

    @dans.setter
    def dans(self, interieur: object):
        if interieur != None and not isinstance(interieur, PoupeeRusse):
            raise TypeError("cet objet n'est pas un objet de type PoupeeRusse")
        self.__dans = interieur

    @contient.setter
    def contient(self, exterieur: object):
        if exterieur != None and not isinstance(exterieur, PoupeeRusse):
            raise TypeError("cet objet n'est pas un objet de type PoupeeRusse")
        self.__contient = exterieur

    # EX05
    def ouvrir(self):
        """Vérifie que la poupée n'est pas ouverte et dans une poupée puis l'ouvre"""
        if not self.est_ouverte and self.dans == None:
            self.est_ouverte = True

    def fermer(self):
        """Vérifie que la poupée est ouverte et n'est pas dans une poupée puis la ferme"""
        if self.est_ouverte and self.dans == None:
            self.est_ouverte = False

    def placer_dans(self, p):
        """met à jour les liens entre la poupée et une autre poupée mise en paramètre"""
        if not isinstance(p, PoupeeRusse):
            raise TypeError("cet objet n'est pas un objet de type PoupeeRusse")

        if (self.dans == None and p.contient == None and not self.est_ouverte and p.est_ouverte and self.taille < p.taille):
            self.dans = p
            p.contient = self

    def sortir_de(self):
        """Vérifie que la poupée est bien dans une autre poupée et que la poupée supérieure est ouverte
        enlève la poupée de la poupée supérieure"""
        if self.dans != None and self.dans.est_ouverte :
            self.dans.contient = None
            self.dans = None

    def __str__(self):
        interieur = self.contient
        reponse = self.nom + " > "
        while(not interieur == None):
            reponse = reponse + interieur.nom+" > "
            interieur = interieur.contient
        return reponse


def main():
    p1= PoupeeRusse("Natasha", 30)
    p2= PoupeeRusse("Alexandra", 20)
    p3= PoupeeRusse("Barbara", 10)
    p4= PoupeeRusse("Svetlana",5)

    p1.ouvrir()
    p2.ouvrir()
    p3.ouvrir()
    p4.placer_dans(p3)
    p3.fermer()
    p3.placer_dans(p2)
    p2.fermer()
    p2.placer_dans(p1)
    p1.fermer()

    print(p1)
    print(p2)
    print(p3)
    print(p4)

    exterieure = PoupeeRusse("Exterieure", 20)
    interieure = PoupeeRusse("Interieure", 10)

    exterieure.ouvrir()
    interieure.placer_dans(exterieure)
    print(interieure)
    print(exterieure)
    interieure.sortir_de()
    print(interieure)
    print(exterieure)

if __name__ == "__main__" :
    main()