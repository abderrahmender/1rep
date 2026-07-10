class magasin:
    def __init__(self, nom, adresse):
        self.nom = nom
        self.adresse = adresse
        self.produits = []

    def ajouter_produit(self, produit):
        self.produits.append(produit)

    def afficher_produits(self):
        for produit in self.produits:
            print(f"Produit: {produit.nom}, Prix: {produit.prix}")
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix
    def exist__produit(self, nom):
        for produit in self.produits:
            if produit.nom == nom:
                return True
        return False
class demande:
    def __init__(self, produit, quantite):
        self.produit = produit
        self.quantite = quantite
    def calculer_prix_total(self):
        return self.produit.prix * self.quantite

def main(): 
    magasin1 = magasin("Supermarché ABC", "123 Rue Principale")
    produit1=input("Entrez le nom du produit 1: ")
    prix1=float(input("Entrez le prix du produit 1: "))
    quantite1=int(input("Entrez la quantité du produit 1: "))
    produit2=input("Entrez le nom du produit 2: ")
    prix2=float(input("Entrez le prix du produit 2: "))
    quantite2=int(input("Entrez la quantité du produit 2: "))
    magasin1.ajouter_produit(Produit(produit1, prix1))
    magasin1.ajouter_produit(Produit(produit2, prix2))
    magasin1.afficher_produits()
    print(f"Le prix total pour {quantite1} {produit1} est: {demande(Produit(produit1, prix1), quantite1).calculer_prix_total()}")
    print(f"Le prix total pour {quantite2} {produit2} est: {demande(Produit(produit2, prix2), quantite2).calculer_prix_total()}")
main()
