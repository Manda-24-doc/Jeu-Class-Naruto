
class Personnage:
    def __init__(self, nom_joueur):
        self.full_life = 5000
        self.current_life = 5000
        self.name = nom_joueur
        print("Un personnage vient d'etre creer", self.name)

    def show_state(self):
        print("ETAT Perso =========")
        print("Name :", self.name)
        print("Life : ", self.current_life,"/ 5000")

    def get_injured(self, rate):
        """if self.current_life == 0:
            print(self.name, " is RIP")
        else:
            print(self.name, "is  alive")"""
        self.current_life -= rate
        

    def is_dead(self):
        if self.current_life == 0 or self.current_life < 0:
            print(self.name, "is died")
        else:                
            print(self.name, "is  alive")

    def mode_ressurection(self):
        self.current_life = 5000   

    def fight(self, autre_Personnage):
        self.get_injured(50)
        autre_Personnage.get_injured(50)
    
    #getters
    def get_name(self):
        return self.name

    #setters
    def set_current_life(self, add):
        self.current_life += add

class tools:
    def __init__(self, un_portion):
        self.portion = un_portion
        self.owner = ""
    
    def state(self):
        print("---(P)---")
        print("Portion :", self.portion)
        if self.owner == "":
            print(self.portion,"Portion libre ___")
        else:
            print("Proprietaire de ce portion est", self.owner)

    def get_portion(self, perso):
        self.owner = perso.get_name()

    def boire(self, perso_owner):
        """
        if perso_owner:
            if self.portion == "alcool":
                perso_owner.current_life -= 1000
            if self.portion == "jus_orange":
                perso_owner.current_life += 500
            else:
                print("Portion pas encore utiliser")
            """
        if perso_owner:
            if self.portion == "soin":
                perso_owner.mode_ressurection()
            if self.portion == "poison":
                perso_owner.is_dead()
            if self.portion == "super man":
                print(perso_owner.get_name(), "vient de passer en mode super man")
                perso_owner.set_current_life(1000)
            else:
                print("cette outil n'a pas de proprietaire")
class Weapon:
    def __init__(self, une_mode):
        self.mode = une_mode
        self.owner = ""

    def get_state(self):
        print("---(W)--")
        print("Mode : ", self.mode)

        if self.owner == "":
            print("Cette arme est libre")
        else:
            print("Le proprietaire de cet arme est ",self.owner)

    def get_owned(self, personnage):
        self.owner = personnage.get_name()

    def use(self, personnage_owner, other_personnage):
        if personnage_owner:
            #mampiasa arme
            if self.mode == "cure dent":
                other_personnage.get_injured(5)
            if self.mode == "epee":
                other_personnage.get_injured(100)
            if self.mode == "Bombe Atomique":
                other_personnage.get_injured(500)
            if self.mode == "Amateratsu":
                other_personnage.get_injured(500)
            if self.mode == "Rasengan":
                other_personnage.get_injured(3000)
            else:
                print("Arme pas encore de propeietaire")

"""
if __name__ == '__main__':
    Mario = Personnage("Mario") # <- constructeur
    Mario.show_state()
    Luiji = Personnage("Luiji")
    Luiji.show_state()
    Mario.get_injured(10)
    Luiji.get_injured(10)
    Mario.is_dead()
    Luiji.is_dead()
    for i in range(3):
        Mario.get_injured(1000)

    Mario.show_state()
    Mario.is_dead()
    Mario.mode_ressurection()
    Mario.show_state()

    bowser = Personnage("bowser")

    Mario.fight(bowser)
    bowser.show_state()
    Mario.show_state()
"""
if __name__ == '__main__':
    #personnage
    Mario = Personnage("Mario")
    bowser = Personnage("bowser")
    
    #Armes
    Amateratsu = Weapon("Amateratsu")

    #dia azon Mario...
    Amateratsu.get_owned(Mario)

    #verification we azon Mario ian ve
    Amateratsu.get_state()

    #nampiasan Mario le Cure dent
    Amateratsu.use(Mario, bowser)

    #de vita
    bowser.show_state()

    #Portion
    soin = tools("soin")

    soin.boire(bowser)

    bowser.show_state()

