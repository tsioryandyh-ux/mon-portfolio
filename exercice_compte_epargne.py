class compteBancaire:
    def __init__(self, titulaire, solde):
        self .titulaire = titulaire
        self .solde = solde
        
    def afficher_solde(self):
        print("titulaire:", self.titulaire)
        print("solde disponible:", self.solde, "Ar")
        
class compteEpargne(compteBancaire):
    def __init__(self, titulaire, solde, taux_interet):
        super().__init__(titulaire, solde)
        self .taux_interet = taux_interet
    
    def afficher_solde(self):
        super().afficher_solde()
        print("taux d'interet :", self.taux_interet, "%")
    
    def calculer_interet(self):
        return self.solde *self.taux_interet / 100
    
compte = compteEpargne("Miora", 500000, 5)
compte.afficher_solde()
print("Montant des interets :",compte.calculer_interet(), "Ar")