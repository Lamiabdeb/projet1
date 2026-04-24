class article:
    __reference: str
    __nom : str
    __prix_hors_taxes: float
    __quantite_en_stock :int
    def __init__(self,reference, nom, prix_hors_taxes, quantite_en_stock):
        self.__reference = reference
        self.__nom = nom
        self.__prix_hors_taxes = prix_hors_taxes
        self.__quantite_en_stock = quantite_en_stock

######geter############################
    def get_nom(self):
        return self.__nom

    def get_prix_hors_taxes(self):
        return self.__prix_hors_taxes

    def get_quantite_en_stock(self):
        return self.__quantite_en_stock

####setter###################################

    def set_nom(self,nouveau_nom):
        if nouveau_nom.strip() != "":
            self.__nom = nouveau_nom
        else:
            print("❌ Nom invalide.")

    def set_prix_hors_taxes(self,nouveau_prix_hors_taxes):
        if nouveau_prix_hors_taxes >=0:
            self.__prix_hors_taxes = nouveau_prix_hors_taxes
        else:
            print("❌ Prix invalide")


    def approvisionner(self, nb_articles: int) :
        if nb_articles >= 0:
            self.__quantite_en_stock += nb_articles
            print("nouvelle quantite en stock : ",self.__quantite_en_stock)
        else:
            print("❌ erreur")


    def set_quantite_en_stock(self,nouvelle_quantite_en_stock):
        if nouvelle_quantite_en_stock >= 0:
            self.__quantite_en_stock += nouvelle_quantite_en_stock
        else:
            print("❌ Quantité invalide")

    def calculer_prix_total(self,nb_articles: int):
        prix_total = nb_articles * self.__prix_hors_taxes *(1.15)
        return prix_total

    def vendre(self,nb_articles):
        if  nb_articles > self.__quantite_en_stock:
            print("❌ Vente non réussie : stock insuffisant")
        else:
            self.__quantite_en_stock = self.__quantite_en_stock-nb_articles
            print("✅ Vente réussie")
            print("quantite restante",self.__quantite_en_stock )
            print("Montant total TTC", self.calculer_prix_total(nb_articles),"$")




    def afficher_info_article(self):
        print("reference : ",self.__reference)
        print("nom : ",self.__nom)
        print("prix_hors_taxes : ",self.__prix_hors_taxes)
        print("quantite_en_stock : ",self.__quantite_en_stock)





boite=article("1234", "boite", 50, 100)

boite.approvisionner(100)

boite.vendre(250)

boite.vendre(50)

boite.afficher_info_article()








