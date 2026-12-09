class Moteur:
    def __init__(self, marque, puissance):
        self.marque = marque
        self.puissance = puissance
        
    def demarrer(self):
        print(f"Le moteur demarre")


class Voiture(Moteur):
    def __init__(self, marque, puissance):
        self.moteur = Moteur(marque, puissance)
    
    def demarrer (self):
        self.moteur.demarrer()
    


voiture = Voiture("Rolls" ,400)
voiture.demarrer()