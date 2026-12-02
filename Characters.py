# This class includes the main 'Character' class as well as all the other subclasses for every hero available.
# Furthermore in this file you will also find the 'Position class which controls the movement through our
# world of...well...text.
# Oh, one thing: Although this version feels relatively balanced with the standard stats I set for all three heros,
# if you want to make the game more challenging or perhaps the opposite of that 
# check out the first three variables of this file or directly manipulate the standard stats of the 'hero' classes. 

#============================================================================================================================================
#============================================================================================================================================

import random
import Text
import Items
import Functions

prob_item = 0.9     # Propability of an item to appear
prob_obst = 0.5     # Propability of an obstacle to appear
prob_fight = 0.5    # Propability of an monster to appear

line = "=" * 100

monsters = []
items = [Items.Helmet(), Items.Plate_Torso(), Items.Magic_Necklace(), Items.Dagger(), Items.Healpotion()] 
c_d = [Text.North, Text.East, Text.South, Text.West]    #c_d means cardinal direction
   
#============================================================================================================================================
#============================================================================================================================================
# Main Class Section

class Character():
    def __init__(self, max_hp, temp_hp, attack, defense):           #temp means temporary
        self.max_hp = max_hp
        self.temp_hp = temp_hp
        self.attack = attack
        self.defense = defense
        self.pos = Position()
        self.temp_fight_text = ""

    def movement(self, direction, pos_counter):
        result = self.pos.movement(direction, pos_counter)
        return result


#============================================================================================================================================

class Position:
    def __init__(self, x=0, y=0):
        self.column = x
        self.row = y
        self.last_dir = ""


    def coordinates(self):
        return (self.column, self.row)


    def movement(self, direction, pos_counter):
        direction = direction.lower()
        opposite_dir = {"n": "s", "s": "n", "o": "w", "w": "o"}             # dir means direction
        last_dir = getattr(self, 'last_dir', "")
        if last_dir and direction == opposite_dir.get(last_dir):
            Functions.retro_print("Dorthin kannst du nicht zurückkehren.")
            Functions.input_and_clear()
            return False

        if direction == "n":
            self.row += 1
            self.last_dir = direction
            if Text.North:
                text = random.choice(Text.North)
                Text.North.remove(text)
                Functions.retro_print("Du gehst nach Norden.\n")
                Functions.retro_print("\n" + text)
                Functions.input_and_clear()
                print("")
                
            
        elif direction == "o":
            self.column +=1
            self.last_dir = direction
            if Text.East:
                text = random.choice(Text.East)
                Text.East.remove(text)
                Functions.retro_print("Du gehst nach Osten.\n")
                Functions.retro_print("\n" + text)
                Functions.input_and_clear()
                print("")
            
        elif direction == "s":
            self.row-=1
            self.last_dir = direction
            if Text.North:
                text = random.choice(Text.South)
                Text.South.remove(text)
                Functions.retro_print("Du gehst nach Süden.\n")
                Functions.retro_print("\n" + text)
                Functions.input_and_clear()
                print("")

        elif direction == "w":
            self.column -=1
            self.last_dir = direction
            if Text.West:
                text = random.choice(Text.West)
                Text.West.remove(text)
                Functions.retro_print("Du gehst nach Westen.\n")
                Functions.retro_print("\n" + text)
                Functions.input_and_clear()
                print("")
        else:
            return False

        if pos_counter < 23:
            if random.random() < prob_fight:
                temp_monster_class = random.choice(monsters)
                monster = temp_monster_class()
                return monster
            elif random.random() < prob_obst:
                obst_text = random.choice(Text.Obstacles)
                Text.Obstacles.remove(obst_text)
                return obst_text
        else:
            return None

#============================================================================================================================================
#============================================================================================================================================
# Subclass Section

class Warrior(Character):
    def __init__(self, max_hp=100, temp_hp=100, attack=10, defense=10, spa_round=0):        #spa stands for special-attack
        super().__init__( max_hp, temp_hp, attack, defense)
        self.name = "Krieger"
        self.berserker_round = spa_round
        self.berserker = False
        self.temp_fight_text = ""

    def movement(self, direction, pos_counter):
        return super().movement(direction, pos_counter)
        

    def special_attack(self):
        if self.berserker_round == 0:
            self.berserker_round = 3
            self.attack += 10
            self.temp_fight_text = "Deine Wut kennt keine Grenzen du aktivierst 'Berserker'! Deine Angriffskraft wird um 10 Punkte erhöht."
            return self.attack
        elif self.berserker_round > 0:
            self.temp_fight_text = "Berserker ist bereits aktiv." 

    def attack_target(self, ziel):
        self.temp_fight_text = "Du greifst mit deinem Schwert an!"
        ziel.take_damage(self.attack)

        if self.berserker_round > 0:
            self.berserker_round -= 1
            if self.berserker_round == 0:
                self.attack -= 10
                print("")
                print(line)
                print("")
                self.temp_fight_text += "\n'Berserker' ist nicht länger aktiv. Deine Angriffskraft wird zurückgesetzt."
        
    def take_direct_hit(self, damage):
        self.temp_hp = int(self.temp_hp - damage)
        if self.temp_hp < 0:
            self.temp_hp = 0

        self.temp_fight_text = f"Du hast {damage} Schaden genommen!"
        return self.temp_hp
        
    def take_damage(self, damage):
        r_damage = damage - self.defense
        if self.defense >= damage:
            self.temp_fight_text = "Deine Rüstung hat den Schaden komplett abgewehrt!"
        else:
            self.temp_hp = int(self.temp_hp - r_damage)

            if self.temp_hp < 0:
                self.temp_hp = 0

            self.temp_fight_text = f"Du hast {r_damage} Schaden genommen!"
        return self.temp_hp

#============================================================================================================================================
            
class Mage(Character): 
    def __init__(self, max_hp=100, temp_hp=100, attack=20, defense=0):
        super().__init__(max_hp, temp_hp, attack, defense)
        self.name = "Magier"
        self.temp_fight_text = ""
        
    def special_attack(self, ziel):
        self.temp_fight_text = "Du entfesselst einen mächtigen Feuerball!"
        self.attack = self.attack * 2
        ziel.take_damage(self.attack)
        self.attack = self.attack * 0.5

    def attack_target(self, ziel):
        self.temp_fight_text = "Du greifst mit einem Zauber an!"
        ziel.take_damage(self.attack)
            
    def take_direct_hit(self, damage):
        self.temp_hp = int(self.temp_hp - damage)
        self.temp_fight_text = f"Du hast {damage} Schaden genommen!"
        return self.temp_hp

    def take_damage(self, damage):
        r_damage = int(damage - self.defense)
        if self.defense >= damage:
            self.temp_fight_text = "Deine Rüstung hat den Schaden komplett abgewehrt!"
        else:
            self.temp_hp = self.temp_hp - r_damage
    
            if self.temp_hp < 0:
                self.temp_hp = 0
    
            self.temp_fight_text = f"Du hast {r_damage} Schaden genommen!"
        return self.temp_hp
        
    def movement(self, direction, pos_counter):
        result = super().movement(direction, pos_counter)
        return result
    
#============================================================================================================================================

class Rogue(Character):
    def __init__(self, max_hp=100, temp_hp=100, attack=15, defense=5, spa_round=0):
        super().__init__(max_hp, temp_hp, attack, defense)
        self.invisability_round = spa_round
        self.name = "Schurke"
        self.temp_fight_text = ""

    def special_attack(self):
        if self.invisability_round == 0:
            self.invisability_round = 3
            self.temp_fight_text = "Du setzt 'Unsichtbarkeit' ein und nimmst für drei runden keinen Schaden."
            print("")
        elif self.invisability_round > 0:
            self.temp_fight_text = "Unsichtbarkeit ist bereits aktiv. Erneute aktivierung nicht möglich."


    def attack_target(self, ziel):
        print("\nDu greifst mit deinem Dolch an!")
        Functions.input_and_clear()
        ziel.take_damage(self.attack)
        if self.invisability_round > 0:
            self.invisability_round -= 1
            if self.invisability_round == 0:
                print("")
                print("Schurke ist wieder sichtbar.")
                print("")


    def take_direct_hit(self, damage):
        self.temp_hp = self.temp_hp - damage
        print (f"Du hast {damage} Schaden genommen!")
        return self.temp_hp


    def take_damage(self, damage):
        r_damage = damage - self.defense
        if self.invisability_round > 0:
            self.temp_fight_text = "Der Angriff ging daneben."
        elif self.defense >= damage:
            self.temp_fight_text = "Deine Rüstung hat den Schaden komplett abgewehrt!"
        else:
            self.temp_hp = self.temp_hp - r_damage
        
            if self.temp_hp < 0:
                self.temp_hp = 0
        
            self.temp_fight_text = f"Du hast {r_damage} Schaden genommen!"
        return self.temp_hp

    def movement(self, direction, pos_counter):
        result = super().movement(direction, pos_counter)
        return result

    #============================================================================================================================================