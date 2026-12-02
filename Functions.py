# In this file are all the functions stored that make the game work. From the very cool retro_print function all over to the main and endboss fight_function.
# Every thing is stored in here.

#============================================================================================================================================
#============================================================================================================================================

import Characters   #File
import random   # Necessary for the random pick of monsters, items and obstacles.
import Text     #File
import Items    #File
import sys      # Enables us to make us of system functions like sys.stdout.write()
import time     # Necessary for the retro_print function to work properly
import os       # Necessary to be able to clear the screen after every input and to make the fight interface work properly.
import msvcrt   # This helps us to make the retro_print function skippable.
import subprocess   # same as os


line = "=" * 100        # Variable to print lines on the screen, to make thing look more organized.

items = [Items.Helmet, Items.Plate_Torso, Items.Magic_Necklace, Items.Dagger, Items.Healpotion]  # Our Item array from which we draw a random item.

#============================================================================================================================================
# This is THE coolest function in the whole game. This makes every be printed out as it was on the NES. (WARNING Retro-Feeling incoming)

def retro_print(text, speed=0.02):  
    skip_effect = False             # Variable we need to make the slow printing skippable. (For all you impatient people out there)

    for letter in text:             # for iterating through every string
        if not skip_effect:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key == b'\r' or key == b'\n':    # If the User hits 'ENTER': set 'skip_effect' Ture
                    skip_effect = True

        if skip_effect:                           
            sys.stdout.write(letter)              # Carry out of the skip_effect
        else:
            sys.stdout.write(letter)             # if not: slow speed
            sys.stdout.flush()
            time.sleep(speed)
    print()

#============================================================================================================================================  
# This function makes the game appeal more interactive. Every time one section is done, we prompt the user to press 'ENTER'

def input_and_clear(text= "[Drücke Enter um Fortzufahren]"):      
    input(text)
    sys.stdout.write("\033[A\033[2K\r")   # Here we tell the game to delete text again, right after the user pressed 'ENTER'.
    sys.stdout.flush()


#============================================================================================================================================  
 # This is almost the same function, with the little difference that we delete the cardinal direction input after the user has chosen one.

def input_and_clear_cd():         
    cd = input()
    sys.stdout.write("\033[A\033[2K\r")
    sys.stdout.flush()
    return cd
    
#============================================================================================================================================     
# Character selection function

def char_select():          
    
    while True:
        input_str = ""
        input_str = input()
        if input_str.isdigit():
            if input_str == "1":                  
                player = Characters.Warrior()
                return player
            if input_str == "2":
                player = Characters.Mage()
                return player
            if input_str == "3":
                player = Characters.Rogue()
                return player
            else: 
                print("Du hast eine ungültige Zahl eingegeben. Bitte versuche es erneut (1, 2, 3): ")
                continue
        else:
            print("Bitte eine gütlige Zahl ein (1, 2, 3): ")
            continue

#============================================================================================================================================   
# Obstacle function to print out the obstacle-text and the quiz related to it.

def obstacle_seq(hero, obstacle_txt):             
    retro_print(obstacle_txt)
    print(line)
    print("")
    temp_question = random.choice(Text.question_pool)
    Text.question_pool.remove(temp_question)        # Here we delete our chosen question, so that we do not encounter the same question twice.
    result = quiz_seq(temp_question)            # Transfer the "question pair" consisting of a question and an answer to the quiz function.
    if result is True:
        print("")
        retro_print("Richtige Antwort! Du übersteigst das Hindernis mit leichtigkeit und schreitest voran.")
        print(line)
        return "right"
    else:                           # If the user fails to answer correctly, we take 10 HP from him.
        obstacle_damage = 10
        hero.temp_hp = hero.temp_hp - obstacle_damage
        retro_print(f"Deine Antwort ist falsch. Du überwindest das Hindernis nur mit Mühe und verletzt dich dabei. Du verlierst {obstacle_damage} HP.")
        return "wrong"
    
#===========================================================================================================
# Quiz function to shuffle the questions and their related answers.
# To fully understand what is happening here, you have to take a look a the Text.py file.
# There I have stored all the questions and answers in different variables and the answers even in an array and then put them togehter
# in a dictionary in order to beeing able to shuffle them.
# This was truly one of the most fascinating and complicated structured function logics I learned about until now.

def quiz_seq(quiz):
    letters=["A", "B", "C", "D"]            # letters that are being put in the dictionary

    temp_question = quiz["question"]        # Storing our question for further use
    temp_answers = quiz["answers"]          # Storing our answers for further use

    random.shuffle(temp_answers)            # mixing all the answers

    print(temp_question)
    print("-" * 100)

    for i, answer in enumerate(temp_answers):       # Putting a letter [A to D] bevor every answer in our answer-dicitonaries (Text.py)
        print(f"{letters[i]} - {answer['text']}")

    print("-" * 100)
    print("Wähle deine Antwort: ")

    while True:                                 # Loop for the User input
        user_input = input().upper().strip()

        if user_input in letters:               # If the user_input is part of the letters Array
            index = letters.index(user_input)   # We store the index of that position

            if temp_answers[index]["richtig"] is True:      # if the answer now behind this index has the vale "right" 
                return True                                 # we return true
            else:
                return False
        else:                                   # if it doesn't, we give him another chance.
            print("Bitte gib eine gültige Anrwortmöglichkeit ein (A, B, C, oder D):")
            continue


#===========================================================================================================
# Custom function to clear our screen

def cls():
    cmd = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(cmd, shell=True)

#===========================================================================================================
# Custom fight interface so that the user can follow the action during the fight.

def fight_interface(hero, monster, text= ""):
    cmd = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(cmd, shell=True)

    print("=" * 100)
    print(f" SPIELER: {hero.name:<15} | HP: {hero.temp_hp}/{hero.max_hp} | ATK: {hero.attack} | DEF: {hero.defense}")
    print("-" * 100)
    print(f" GEGNER: {monster.name:<15} | HP: {monster.hp}/{monster.max_hp} | ATK: {monster.attack} | DEF: {monster.defense}")
    print("=" * 100)
    print("")

    if text: 
        retro_print(text)

#===========================================================================================================
# Fight function for normal monsters.
# The development of this function was also very intersting. 
# To learn that you can simply grab attributes by simply calling them was mindblowing an made things so much easier.
# Because of this discovery you will encounter the variable 'temp_fight_text' all over the place, which i used
# to store all the different fighting strings through out the whole process of the fight in.


def n_fight(hero, monster):                        # n = normal
    round_counter = 0
    start_text = getattr(monster, 'appearance', "")     
    fight_interface(hero, monster, start_text)
    input_and_clear()

    while hero.temp_hp > 0 and monster.hp > 0:
        hero.temp_fight_text = ""
        monster.temp_fight_text = ""
        monster.attack_target(hero)
        
        text_monster_attack = getattr(monster, 'temp_fight_text', "")
        text_hero_damage = getattr(hero, 'temp_fight_text', "")

        all_text_monster = text_monster_attack
        if text_hero_damage and text_hero_damage != text_monster_attack:
            all_text_monster += f"\n{text_hero_damage}"

        fight_interface(hero, monster, all_text_monster)
        input_and_clear()


        if hero.temp_hp <= 0:
            fight_interface(hero, monster, "Du wurdest besiegt!")
            return "lost"  

        round_counter += 1

        hero.temp_fight_text = ""
        monster.temp_fight_text = ""

        
        if round_counter >= 5:
            fight_interface(hero, monster, "Deine Spezialfähigkeit ist bereit!")
            input_and_clear()

            if isinstance(hero, Characters.Warrior) or isinstance(hero, Characters.Rogue):
                hero.special_attack()
            elif isinstance (hero, Characters.Mage):
                hero.special_attack(monster)

            text_hero_special = getattr(hero, 'temp_fight_text', "")
            text_monster_damage = getattr(monster, 'temp_fight_text', "")

            all_text_special = text_hero_special
            if text_monster_damage and text_monster_damage != text_hero_special:
                all_text_speciel += f"\n{text_monster_damage}"

            fight_interface(hero, monster, all_text_special)
            round_counter = 0
            input_and_clear()

            if monster.hp <= 0:
                fight_interface(hero, monster, f"Du hast {monster.name} besiegt!")
                return "won"

        else: 
            hero.attack_target(monster)

            text_hero_attack = getattr(hero, 'temp_fight_text', "")
            text_monster_damage = getattr(monster, 'temp_fight_text', "")

            all_text_hero = text_hero_attack
            if text_monster_damage and text_monster_damage != text_hero_attack:
                all_text_hero += f"\n{text_monster_damage}"

            fight_interface(hero, monster, all_text_hero)
            input_and_clear()
            
            if monster.hp <= 0:
                fight_interface(hero, monster, f"Du hast {monster.name} besiegt!")
                return "won"
            
#===========================================================================================================
# Fight functions for the enboss fight

def e_fight(hero, endboss):         #e = endboss
    round_counter = 0
    start_text = getattr(endboss, 'appearance', "")
    fight_interface(hero, endboss, start_text)
    input_and_clear()

    while hero.temp_hp > 0 and endboss.hp > 0:

        if round_counter >= 5:
            hero.temp_fight_text = ""
            endboss.temp_fight_text = ""

            endboss.special_attack(hero)
            
            text_boss_special = getattr(endboss, 'temp_fight_text', "")
            text_hero_damage = getattr(hero, 'temp_fight_text', "")
            
            all_text_boss_special = text_boss_special
            if text_hero_damage and text_hero_damage != text_boss_special:
                all_text_boss_special += f"\n{text_hero_damage}"
                
            fight_interface(hero, endboss, all_text_boss_special)
            input_and_clear()
            
            if hero.temp_hp <= 0:
                fight_interface(hero, endboss, "Du wurdest vernichtend geschlagen... Das Spiel ist vorbei.")
                return "lost"
            
            fight_interface(hero, endboss, "Deine Spezialfähigkeit ist bereit!")
            input_and_clear()

            hero.temp_fight_text = ""
            endboss.temp_fight_text = ""

            if isinstance(hero, Characters.Warrior) or isinstance(hero, Characters.Rogue):
                hero.special_attack()
            elif isinstance(hero, Characters.Mage):
                hero.special_attack(endboss)
                
            text_hero_special = getattr(hero, 'temp_fight_text', "")
            text_boss_damage = getattr(endboss, 'temp_fight_text', "")
            
            all_text_hero_special = text_hero_special
            if text_boss_damage and text_boss_damage != text_hero_special:
                all_text_hero_special += f"\n{text_boss_damage}"
                
            fight_interface(hero, endboss, all_text_hero_special)
            round_counter = 0
            input_and_clear()
            
            if endboss.hp <= 0:
                fight_interface(hero, endboss, f"Unglaublich! Du hast {endboss.name} mit deiner Spezial-Attacke vernichtet!")
                return "won"
                
        else: 
            hero.temp_fight_text = ""
            endboss.temp_fight_text = ""

            endboss.attack_target(hero)
            
            text_boss_attack = getattr(endboss, 'temp_fight_text', "")
            text_hero_damage = getattr(hero, 'temp_fight_text', "")
            
            all_text_boss = text_boss_attack
            if text_hero_damage and text_hero_damage != text_boss_attack:
                all_text_boss += f"\n{text_hero_damage}"
                
            fight_interface(hero, endboss, all_text_boss)
            input_and_clear()
            
            if hero.temp_hp <= 0:
                fight_interface(hero, endboss, "Du wurdest vernichtend geschlagen... Das Spiel ist vorbei.")
                return "lost"    
            
            hero.temp_fight_text = ""
            endboss.temp_fight_text = ""

            hero.attack_target(endboss)
            
            text_hero_attack = getattr(hero, 'temp_fight_text', "")
            text_boss_damage = getattr(endboss, 'temp_fight_text', "")
            
            all_text_hero = text_hero_attack
            if text_boss_damage and text_boss_damage != text_hero_attack:
                all_text_hero += f"\n{text_boss_damage}"
                
            fight_interface(hero, endboss, all_text_hero)
            input_and_clear()
            
            round_counter += 1
            
            if endboss.hp <= 0:
                fight_interface(hero, endboss, f"Sieg! Du hast den Häckerkönig {endboss.name} endgültig besiegt und die IT gerettet!")
                return "won"

#============================================================================================================================================