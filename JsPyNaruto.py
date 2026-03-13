class Personnage:
    def __init__(self, nom_joueur):
        self.nom = nom_joueur
        self.vie = 10000
        print("Un joueur vient de participer, porté le nom :",self.nom)

    def Info_joueurs(self):
        print("Informations du joueur: ")
        if self.nom == "Naruto":
            print("Nom est ",self.nom)
            print("Vie = ",self.vie,"/10000")
            print("Son technique secret est Démon 9 queux")
            if self.vie <= 0:
                self.Decede()
        if self.nom == "Sasuke":
            print("Nom est ",self.nom)
            print("Vie = ",self.vie,"/10000")
            print("Son technique secret est Sussano")
            if self.vie <= 0:
                self.Decede()

    def Decede(self):
        if self.vie <= 0:
            print(self.nom,"a perdu !")
        else:
            print(self.nom,"est vivant !")

    def RecevoirDegats(self, degats):
        self.vie -= degats

    def Soin(self, augmenteVie):
        self.vie += augmenteVie

    def PrendNom(self):
        return self.nom

    def PrendVie(self):
        return self.vie

class Victoire:
    def __init__(self):
        self.joueur = ""
        self.vie = 0
    
    def PrendVictoireNom(self, nom_joueur):
        self.joueur = nom_joueur.PrendNom()

    def PrendVictoireVie(self, vie):
        self.vie = vie.PrendVie()

    def Victoire(self, adversaire):
        if self.vie == adversaire.vie:
            print("Pas de gagnant")
        elif self.vie > adversaire.vie:
            print(self.joueur,"a gagné")
        else:
            print(adversaire.nom,"a gagné")

class outils:
    def __init__(self, portion):
        self.portion = portion
        self.proprietaire = ""
    
    def InfoPortion(self):
        print("Information du portion :")
        if self.proprietaire == "":
            print(self.portion,"est un outil libre")
        else:
            print(self.proprietaire, "est le propriétaire de cet outil")

    def PrendPortion(self, receveurPortion):
        self.proprietaire = receveurPortion.PrendNom()

    def UtiliserPortion(self, nom_joueur):
        if nom_joueur:
            if self.portion == "soin":
                nom_joueur.Soin(1000)
            if self.portion == "poison":
                nom_joueur.RecevoirDegats(1000)
            else:
                print(self.portion,"n'a pas de propriétaire")

class techniqueDeCombat:
    def __init__(self, techniqueCombat):
        self.technique = techniqueCombat
        self.proprietaire = ""

    def prendTecnique(self, proprietaireTecnique):
        self.proprietaire = proprietaireTecnique.PrendNom()

    def InfoTechnique(self):
        if self.proprietaire == "Naruto":
            print("Le meilleur téchhnique de",self.proprietaire,"est le Rasegan")
        elif self.proprietaire == "Sasuke":
            print("Le meilleur téchnique de",self.proprietaire," est le Shidori")
        elif self.proprietaire == "":
            print("Técnique ou propriétaire inconnue !")


    def UltimTechniqueDeJoueur(self, autre_joueur):
        if self.proprietaire == "Naruto":
            if self.technique == "Rasegan":
                autre_joueur.RecevoirDegats(4000)
            if self.technique == "Rasegan etoile":
                autre_joueur.RecevoirDegats(5000)
            if self.technique == "clone":
                autre_joueur.RecevoirDegats(1000)
            if self.technique == "Demon Renard":
                autre_joueur.RecevoirDegats(8000)

        elif self.proprietaire == "Sasuke":
            if self.technique == "Shidori":
                autre_joueur.RecevoirDegats(4000)
            if self.technique == "Shidori puissant":
                autre_joueur.RecevoirDegats(5000)
            if self.technique == "Sharingan":
                autre_joueur.RecevoirDegats(2000)
            if self.technique == "Sussano":
                autre_joueur.RecevoirDegats(7000)
    
if __name__ == '__main__':
    Naruto = Personnage("Naruto")
    Naruto.Info_joueurs()

    Sasuke = Personnage("Sasuke")
    Sasuke.Info_joueurs()

    Sussano = techniqueDeCombat("Sussano")
    Sussano.prendTecnique(Sasuke)
    Sussano.UltimTechniqueDeJoueur(Naruto)

    Shidori = techniqueDeCombat("Sharingan")
    Shidori.prendTecnique(Sasuke)    
    #Shidori.InfoTechnique()
    Shidori.UltimTechniqueDeJoueur(Naruto)

    Demon = techniqueDeCombat("Demon Renard")
    Demon.prendTecnique(Naruto)
    Demon.UltimTechniqueDeJoueur(Sasuke)

    Naruto.Info_joueurs()
    Sasuke.Info_joueurs()

    victoire = Victoire()
    victoire.PrendVictoireNom(Naruto)
    victoire.PrendVictoireVie(Naruto)
    victoire.Victoire(Sasuke)