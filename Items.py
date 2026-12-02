# By this point i dont quit know if i should further describe whats in the files but yeah this is the Items-file.
# Here you will find the main class 'Item' and all the sub-classes for initiating the Item Objects.
#============================================================================================================================================
#============================================================================================================================================
# Main Class Section 

class Item():
    def __init__(self, hp=0, attack=0, defense=0):
        self.hp = hp
        self.attack = attack
        self.defense = defense

#============================================================================================================================================
#============================================================================================================================================
# Subclass Section

class Plate_Torso(Item):
    def __init__(self, defense=10):
        super().__init__(defense=defense)

    def assign(self, player):
        player.defense += self.defense
        print(f"Du siehst dich um und findest durch Zufall einen alten aber sehr gut erhaltenen Plattentorso. Du ziehst ihn an und erhälst {self.defense} Verteidungspunkte.")

#============================================================================================================================================

class Helmet(Item):
    def __init__(self, defense=5):
        super().__init__(defense=defense)

    def assign(self, player):
        player.defense += self.defense
        print(f"Vor dir scheppert etwas Metallisches auf den Boden! Es ist ein Helm. Du nimmst ihn und setzt ihn auf. Du erhälst zusätzliche {self.defense} Verteidigungspunkte.")

#============================================================================================================================================

class Magic_Necklace(Item):
    def __init__(self, hp=20):
        super().__init__(hp=hp)

    def assign(self, player):
        player.max_hp += self.hp
        player.temp_hp = player.max_hp
        print(f"Du findest am Boden eine Magische Halskette. Sie verleiht dir zusätzliche {self.hp} max. HP.")

#============================================================================================================================================

class Dagger(Item):
    def __init__(self, attack=5):
        super().__init__(attack=attack)

    def assign(self, player):
        player.attack += self.attack
        print(f"Vor dir im Boden steckt ein Dolch. Du nimmst ihn auf und er verleiht dir zusätzliche {self.attack} Angriffspunkte.")

#============================================================================================================================================

class Healpotion(Item):
    def __init__(self, hp=20):
        super().__init__(hp=hp)

    def assign(self, player):
        if player.temp_hp == player.max_hp:
            None
            print(f"Du findest einen Heiltrank aber du bist bereits komplett erholt.")
        else:
            player.temp_hp = player.max_hp
            print(f"Etwas rollt aus einem Schatten vor dir heraus. Es ist ein Heiltrank. Du trinkst ihn und deine HP werden komplett aufgefüllt.")

#============================================================================================================================================
