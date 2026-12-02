# This ist the main-class in which all the Code from the other files comes together and is controlled
# in order to make this game work. 
# All the functions are explained in the functions file.

import Monster
import Characters
import Text
import Functions
import random

running = True                              # Condition for the gameloop to work
line = "=" * 150                            # Variable to print lines on the screen, to make thing look more organized.
pos_counter = 10                             # The counter of areas you have gone through (Put it to one point under the endboss-appearance number if you want a hardcore expirience).
Characters.monsters= [Monster.Goblin, Monster.Imp, Monster.Demon]       # Array of monster from where we draw our random monster for the fight logic


while running == True:                              # Beginning of the Main game loop

    print("")
    print(line)
    print("")
    Functions.retro_print(Text.b_text)                             # Here the beginning text is printed
    Functions.input_and_clear()
    print(line)
    print("")
    print(Text.c_select)                                           # Here we print our Character-Select text on to the terminal
    player = Functions.char_select()
    print("")
    print(line)
    Functions.retro_print(Text.first_section)
    while True:                                                   # Deeper loop for further iteration through the world
        movement_str = ""
        user_input = Functions.input_and_clear_cd()
        if user_input.isalpha():
            movement_str = user_input.lower().strip()
            movement = player.movement(movement_str, pos_counter)
            if movement is False:
                print("In diese Richtung kannst du nicht gehen. Wähle erneut: ")
                continue
            else:
                pos_counter +=1
        else: 
            Functions.cls()
            print("Ungültige Eingabe! Bitte nutze n, s, o oder w.")
            print(Text.regular_input)
            continue
        if pos_counter == 14:                                       # This is the statement to check for the endboss to appear.
            boss = Monster.Endboss()
            result = Functions.e_fight(player, boss)
            if result == "won":
                Functions.retro_print(Text.w_text)
                running = False
                break
            elif result == "lost":
                Functions.retro_print(Text.l_text)
                running = False
            break
        if isinstance(movement, Monster.Enemie):                    # Here we check if a monster is drawn form the array.
            print(line)
            print("")
            temp_monster = movement
            result = Functions.n_fight(player, temp_monster)
            if result == "lost":
                print("")
                print(line)
                print(Text.l_text)
                running = False
                break
            elif result == "won":
                Functions.cls()
                if random.random() < Characters.prob_item:                  # When the fight is won, we check if an random item has been initiated.
                    rand_item = random.choice(Characters.items)
                    rand_item.assign(player)
                    Functions.input_and_clear()
                Functions.cls()
                print(Text.regular_input)
                continue
        elif isinstance(movement, str):                                     # Here we check if a random obstacle has been initiated.
            temp_obstacle = movement
            result = Functions.obstacle_seq(player, temp_obstacle)
            Functions.input_and_clear()
            if result == "right":
                if random.random() < Characters.prob_item:                  # Same as in the fight logic. If we type in the right answer, we check if a random item has been drawn.
                    rand_item = random.choice(Characters.items)
                    rand_item.assign(player)
                    Functions.input_and_clear()
                print(Text.regular_input)
                continue
        elif movement == None:                                              # If no endboss, fight or obstacle appeared. Just ask for the cardinal direction.
            Functions.cls()
            print(Text.regular_input)
        continue                                    # And we start over again.

    

    

