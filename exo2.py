class Formation:
    def __init__(self, intitule, durée):
        self.intitule = intitule
        self.durée = durée
        
class Etudiant:
    def __init__(self, nom, age, formation):
        self.nom = nom
        self.age = age
        self.formation = formation
        
    def afficher_informations(self):
        print(f"Nom :{self.nom}")
        print(f"Age :{self.age}")
        print(f"Formation :{self.formation.intitule}")


formation1 = Formation("Developpeur", 24)

Etudiant1 = Etudiant("Liva", 23, formation1)
Etudiant2 = Etudiant("Aina", 25, formation1)

#afficher les informations
print("Etudiant1")
Etudiant1.afficher_informations()
print("Etudiant2")
Etudiant2.afficher_informations()
