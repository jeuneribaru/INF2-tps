import csv

class Etudiant:
    """
    Classe représentant un étudiant
    """
    def __init__(self, nom: str, annee_naissance: int, gpa: float, connais_python: bool):
        # L'appel de self.nom, etc appelle les setters
        self.nom = nom
        self.annee_naissance = annee_naissance
        self.gpa = gpa
        self.connais_python = connais_python

    #Accesseurs

    @property
    def nom(self):
        return self._nom

    @nom.setter
    def nom(self, value):
        if not isinstance(value, str):
            raise TypeError("Le nom doit être une chaine de caractères.")
        self._nom = value

    @property
    def annee_naissance(self):
        return self._annee_naissance

    @annee_naissance.setter
    def annee_naissance(self, value):
        if not isinstance(value, int):
            raise TypeError("L'année de naissance doit être un entier.")
        self._annee_naissance = value

    @property
    def gpa(self):
        return self._gpa

    @gpa.setter
    def gpa(self, value):
        if not isinstance(value, (float, int)):
            raise TypeError("Le gpa doit être un nombre réel")
        self._gpa = float(value)

    @property
    def connais_python(self):
        return self._connais_python 

    @connais_python.setter
    def connais_python(self, value):
        if not isinstance(value, bool):
            raise TypeError("connais_python doit être un booléen.")
        self._connais_python = value


    def to_dict(self):
        """
        Retourne un dictionnaire décrivant l’objet de type Etudiant
        """
        return {
            "nom": self.nom,
            "annee_naissance": self.annee_naissance,
            "gpa": self.gpa,
            "connais_python": self.connais_python
            }

    @classmethod
    def from_dict(cls, dictionnaire):
        """
         prend en paramètre un dictionnaire de même format que celui produit par Etudiant.to_dict 
         et l’utilise pour instancier un objet de type Etudiant
        """
        nom = str(dictionnaire["nom"])
        annee_naissance = int(dictionnaire["annee_naissance"])
        gpa = float(dictionnaire["gpa"])
        connais_python_str = str(dictionnaire["connais_python"]).strip().lower()
        connais_python = connais_python_str == 'true'
        return cls(nom, annee_naissance, gpa, connais_python)

class Groupe:
    """
    Classe représentant un groupe (une liste d'étudiants)
    """
    def __init__(self, liste_etudiants=None):
        if liste_etudiants is None:
            self.etudiants = []
        elif isinstance(liste_etudiants, list):
            self.etudiants = liste_etudiants
        else : raise TypeError("La liste d'étudiants n'est pas au bon format")

    def sauvegarder_csv(self, nom_fichier):
        '''
        prend en paramètre un nom de fichier csv et sauvegarde 
        la liste des objets Etudiant dans ce fichier. 
        '''
        if not self.etudiants:
            print("Le groupe est vide")
            return
    
        en_tetes = ["nom", "annee_naissance", "gpa", "connais_python"]

        with open(nom_fichier, mode='w', newline='', encoding='utf-8') as fichier_csv:
            writer = csv.DictWriter(fichier_csv, fieldnames=en_tetes)
            writer.writeheader()

            for etudiant in self.etudiants:
                writer.writerow(etudiant.to_dict())
    
    @classmethod
    def charger_csv(cls, nom_fichier):
        ''' 
        prend en paramètre un nom
        de fichier csv et instancie un objet de type Groupe en lisant ce fichier
        '''
        etudiants_charges = []
        with open(nom_fichier, mode='r', newline='', encoding='utf-8') as fichier_csv:
            reader = csv.DictReader(fichier_csv)
            for ligne in reader:
                etudiant = Etudiant.from_dict(ligne)
                etudiants_charges.append(etudiant)
        
        return cls(etudiants_charges)

def main():
    """
    Programme principal
    """
    e1 = Etudiant("Alice", 2001, 3.8, True)
    e2 = Etudiant("Bob", 2000, 2.5, False)
    e3 = Etudiant("Charlie", 2002, 4.0, True)

    mon_groupe = Groupe([e1, e2, e3])
    nom_du_fichier = "etudiants.csv"

    mon_groupe.sauvegarder_csv(nom_du_fichier)

    for etudiant in mon_groupe.etudiants:
        print(f"Nom: {etudiant.nom} | Année: {etudiant.annee_naissance} | GPA: {etudiant.gpa} | Python: {etudiant.connais_python}")

    groupe_charge = Groupe.charger_csv(nom_du_fichier)

    for etudiant in groupe_charge.etudiants:
        print(f"Nom: {etudiant.nom} | Année: {etudiant.annee_naissance} | GPA: {etudiant.gpa} | Python: {etudiant.connais_python}")

if __name__ == "__main__" : 
    main()