from math import pi

with open("poeme.txt", "r", encoding="utf-8") as f:
    contenu = f.read()
contenu = contenu.replace(".", "")
contenu = contenu.replace(",", "")
contenu = contenu.replace(" !", "")
contenu = contenu.replace(" ?", "")
contenu = contenu.replace("'", " ")
contenu = contenu.split()
print(contenu)

chaine = ""
chaine_pi = str(pi)
for i in range(len(contenu)) : 
    chaine += str(len(contenu[i]))
    if i == 0 : 
        chaine += "."

print(chaine[:17] == chaine_pi) #renvoie true, chaine à été réduite car math.pi fait un arrondi

with open('resultat.txt', "w", encoding="utf-8") as g :
    g.write(chaine)