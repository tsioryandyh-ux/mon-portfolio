class Formation:
    def __init__(self, intitule, durée):
        self.intitule = intitule
        self.durée = durée
        
class Etudiant:
    def __init__(self, nom, age, formation):
        self.nom = nom
        self.age = age
        self.formation = formation
        
    def afficher_information(self):
        print(f"nom :{self.nom}")
        print(f"age :{self.age}")
        print(f"formation :{self.formation}")


formation1 = Formation("Developpeur", 24)

Etudiant1 = Etudiant("Liva", 23, "formation1")
Etudiant2 = Etudiant("Aina", 25, "formation")

#afficher chaque information
print("Etudiant1")
Etudiant1.afficher_information()
print("Etudiant2")
Etudiant2.afficher_information()
