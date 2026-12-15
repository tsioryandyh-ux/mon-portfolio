class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix
        
class Commande:
    def __init__(self, produit, quantite):
        self.produit = produit
        self.quantite = quantite
        
    def calculer_total(self):
        return self.produit.prix 
    
    def afficher(self):
        print(f"{self.produit.nom} : {self.quantite} : {self.calculer_total()}")


produit = Produit("Lunette" , 35000,)

commande = Commande(produit, 3)

print("Montant total:", commande.calculer_total(), "Ar")

commande.afficher()