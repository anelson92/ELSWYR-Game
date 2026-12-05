## console menu controls our in game menu 
from consolemenu import * 
from consolemenu.items import *

import os 
import sys

# os & sys retrieve the path to the executable main.py and start a new instance when a new game is requested 
def restart_game():
    os.execv(sys.executable, [sys.executable] + sys.argv)

def display_help():
    print("""
        HELP INFO

        To play this game, use single digit inputs to proceed
        through the game.

        If you would like to start over at any point press M
        and your choice will be confirmed.

        ************************************************************

        If you would like to go back and alter your choice, choose the previous room choice.

        ************************************************************

        To access your inventory, choose I from the choices menu. 
        
        ************************************************************

        Like to give feedback or need support?
        Email us at amanda92nelson@gmail.com
        """)

    input("\nPress Enter to return to the menu...")

def open_menu():

    # create main menu
    menu = ConsoleMenu("--- ELSWYR HELP MENU ---", exit_option_text = "Resume Game")

    # submenu for restart confirmation
    submenu = ConsoleMenu("Are you sure you want to restart the game?", exit_option_text="No, return to menu.")

    subitem1 = FunctionItem("Yes, restart game.", restart_game)

    # menu items
    item1 = FunctionItem("Display Help Info", display_help)
    item2 = SubmenuItem("Restart Game", submenu, menu=menu)

    menu.append_item(item1)
    menu.append_item(item2)

    submenu.append_item(subitem1)

    menu.show()
