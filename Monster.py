# In this file you will find the Monster-Classes, which are consisting of a main Class called 'Enemie' and the subclasses 
# for every monster that you will encounter during the game. 


line = "=" * 150

class Enemie():
    def __init__(self, hp, attack, defense):
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.temp_fight_text = ""

    def take_damage (self, damage):
        r_damage = int(damage - self.defense)
        if self.defense > damage:
            self.temp_fight_text ="Der Angriff ging daneben."
            return 0
        else:
            self.hp = self.hp - r_damage
        return r_damage

#============================================================================================================================================

class Endboss(Enemie):
    def __init__(self, hp=150, attack=25, defense=10, spa_round=0):
        super().__init__(hp, attack, defense)
        self.destruction_round = spa_round
        self.name = "Hackerkönig"
        self.max_hp = hp
        self.temp_fight_text = ""
        self.appearance = '''       Plötzlich wird es totenstill um dich herum. Für einen Moment lauschst du purem Nichts.

    Du vernimmst ein leichtes vibrieren unter deinen Füßen, das mit jeder Sekunde exponentiell stärker zu werden scheint. 

    Nach kurzer Zeit ist aus dem vibrieren ein Erdbeben geworden, was dich so stark erschüttert, dass du hinfällst.

    Vor dir öffnet sich der Boden unter ohrenbetäubendem Lärm...heißes Dampf tritt aus...der sofort die ganze Umgebung einhüllt...deine Haut brennt.

    Das Erdbeeben versiegt. Wieder stille...deine Ohren klingeln vom Lärm...der Damp verfliegt allmählich.

    Plötzlich entdeckst du im Nebel einen Thron aus Stein, der an der Spitze einer breiten 10 Stufigen Treppe steht.

    Auf dem Thron sitzt eine Gestalt in Jeans und einem schwarzen kaputzen Pullover, in gelangweilter Pose, das Gesicht vom Schatten seiner Kaputze bedeckt wird. 

    Eine Stimme erklingt....
                 
            "Na das hat ja Ewigkeiten gedauert. Ich dachte schon du schaffst es nie bis hier her. 
            Endlich bist du hier, damit ich dich für immer vernichten und dein System an mich reißen kann!"'''

    def special_attack(self, target):
        if self.destruction_round == 0:
            self.destruction_round = 3
            self.attack += 10
            self.temp_fight_text = f"{self.name} setzt 'Zerstörung' ein! Seine Angriffskraft steigt um 10 Punkte."
            target.take_direct_hit(50)
            return self.attack

    def attack_target(self, target):
        self.temp_fight_text = f"{self.name} holt zu einem mächtigen Schlag aus!" 
        target.take_damage(self.attack)
        
        if self.destruction_round > 0:
            self.destruction_round -= 1
            if self.destruction_round == 0:
                self.attack -= 10
                self.temp_fight_text += f"\n'Zerstörung' ist abgeklungen. Die Angriffskraft von {self.name} normalisiert sich."

    def take_damage(self, damage):
        r_damage = super().take_damage(damage)
        if self.hp < 0:
            self.hp = 0
            
        if r_damage > 0:
            if self.temp_fight_text:
                self.temp_fight_text += f"{self.name} nimmt {r_damage} Schaden."
            else:
                self.temp_fight_text = f"{self.name} nimmt {r_damage} Schaden."
        else:
            if self.temp_fight_text:
                self.temp_fight_text += f"{self.name} blockt den Schaden ab!"
            else:
                self.temp_fight_text = f"{self.name} blockt den Schaden ab!"
        return self.hp

    def end_of_draw(self):
        if self.destruction_round > 0:
            self.destruction_round -= 1
            if self.destruction_round == 0:
                self.attack -= 10


#============================================================================================================================================

class Goblin(Enemie):
    def __init__(self, hp=50 , attack=10, defense=5):
        super().__init__(hp, attack, defense)
        self.name = "Goblin"
        self.max_hp = hp
        self.temp_fight_text = ""
        self.appearance = '''   Plötzlich springt ein magerer, grünhäutiger Goblin aus dem Schatten hervor, ein rostiges Messer in seinen klauenartigen Fingern. 

    Seine gelben Augen funkeln vor Bosheit, sein zahnloses Grinsen zeigt, dass er Spaß an diesem Kampf haben wird.'''

    def attack_target(self, target):
        self.temp_fight_text = f"{self.name} setzt 'Hieb' ein."
        target.take_damage(self.attack)
          
    
    def take_damage(self, damage):
        r_damage = super().take_damage(damage)
        if self.hp < 0:
            self.hp = 0
        if r_damage > 0:
            self.temp_fight_text += f"{self.name} nimmt {r_damage} Schaden."
        return self.hp

#============================================================================================================================================

class Imp(Enemie):
    def __init__(self, hp=30, attack=15, defense=0):
        super().__init__(hp, attack, defense)
        self.name = "Kobold"
        self.max_hp = hp
        self.temp_fight_text = ""
        self.appearance = '''   Ein koboldartiges Wesen springt aus deinem Schatten, sein spitzes Gesicht verzerrt vor Schadenfreude. 

   In seinen kleinen Händen funkelt bereits etwas, das dir gehört – und er sieht nicht so aus, als würde er es freiwillig zurückgeben.\n'''
    
    def attack_target(self, ziel):
        self.temp_fight_text = f"{self.name} setzt 'Kratzen' ein."
        ziel.take_damage(self.attack)
        

    def take_damage(self, damage):
        r_damage = super().take_damage(damage)
        if self.hp < 0:
            self.hp = 0
        if r_damage > 0:
            self.temp_fight_text += f"{self.name} nimmt {r_damage} Schaden."
        return self.hp
            
#============================================================================================================================================

class Demon(Enemie):
    def __init__(self, hp=75, attack=15, defense=0):
        super().__init__(hp, attack, defense)
        self.name = "Dämon"
        self.max_hp = hp
        self.temp_fight_text = ""
        self.appearance = '''   Ein widerliches Knacken ertönt, als ein Wesen aus der Dunkelheit tritt: hochgewachsen, mit brennenden Augen und krallenbewehrten Händen. Seine Stimme ist tief, fast wie ein Echo aus der Hölle selbst:

            "Sterbliches Wesen... dein Ende ist nah."'''
    
    def attack_target(self, ziel):
        self.temp_fight_text = f"{self.name} setzt 'Schwarze Magie' ein."
        ziel.take_damage(self.attack)
        

    def take_damage(self, damage):
        r_damage = super().take_damage(damage)
        if self.hp < 0:
            self.hp = 0

        if r_damage > 0:
            self.temp_fight_text = f"{self.name} nimmt {r_damage} Schaden."

        return self.hp

#============================================================================================================================================