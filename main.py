
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# MAIN ADVENTURE SYSTEM
# ==========================================

import json
import os

from player import create_player, show_stats
from enemies import create_enemy
from bosses import create_boss
from battle import start_battle
from shop import open_shop


SAVE_FILE = "savegame.json"


# ==========================================
# SAVE GAME
# ==========================================

def save_game(player):

    try:
        with open(SAVE_FILE, "w") as file:
            json.dump(player, file, indent=4)

        print("\nGame saved successfully!")

    except Exception as error:
        print("\nUnable to save game:", error)


# ==========================================
# LOAD GAME
# ==========================================

def load_game():

    if not os.path.exists(SAVE_FILE):
        print("\nNo saved game found!")
        return None

    try:
        with open(SAVE_FILE, "r") as file:
            player = json.load(file)

        # Add defaults for older save files
        player.setdefault("current_region", "Village")
        player.setdefault("unlocked_regions", ["Village"])
        player.setdefault("unlocked_skill_levels", [])
        player.setdefault("unlocked_passives", [])
        player.setdefault("unlocked_level_cap", 10)
        player.setdefault("enemies_defeated", 0)
        player.setdefault("bosses_defeated", 0)
        player.setdefault("gold", 0)
        player.setdefault("inventory", [])

        print("\nSaved game loaded successfully!")
        return player

    except (json.JSONDecodeError, OSError, TypeError) as error:
        print("\nUnable to load saved game:", error)
        return None


# ==========================================
# START MENU
# ==========================================

def start_menu():

    while True:

        print("\n========================================")
        print("       LEGENDS OF THE FORGOTTEN REALM")
        print("========================================")

        print("1. New Game")
        print("2. Load Saved Game")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":

            player = create_player()

            if player is not None:
                return player

            print("Unable to create character.")

        elif choice == "2":

            player = load_game()

            if player is not None:
                return player

        elif choice == "3":

            print("\nThank you for playing!")
            return None

        else:
            print("\nInvalid choice! Please try again.")


# ==========================================
# MAIN ADVENTURE
# ==========================================

def main():

    player = start_menu()

    if player is None:
        return

    print("\nYour adventure begins!")

    show_stats(player)

    while player["hp"] > 0:

        print("\n========================================")
        print("             ADVENTURE MENU")
        print("========================================")

        print("Region:", player.get("current_region", "Village"))
        print("Level:", player["level"])

        print("\n1. Explore and Fight")
        print("2. View Player Statistics")
        print("3. Open Shop")
        print("4. Save Game")
        print("5. Exit Game")

        choice = input("\nChoose an option: ").strip()

        # ==================================
        # VIEW PLAYER STATISTICS
        # ==================================

        if choice == "2":

            show_stats(player)

        # ==================================
        # OPEN SHOP
        # ==================================

        elif choice == "3":

            open_shop(player)
            save_game(player)

        # ==================================
        # SAVE GAME
        # ==================================

        elif choice == "4":

            save_game(player)

        # ==================================
        # EXIT GAME
        # ==================================

        elif choice == "5":

            save_game(player)

            print("\nThank you for playing!")
            print("Your progress has been saved.")
            break

        # ==================================
        # EXPLORE AND FIGHT
        # ==================================

        elif choice == "1":

            current_level = player["level"]
            level_cap = player.get("unlocked_level_cap", 10)

            print("\n========================================")
            print("               EXPLORATION")
            print("========================================")

            print("Current Region:", player.get("current_region", "Village"))
            print("Current Level:", current_level)
            print("Current Level Cap:", level_cap)

            # Check whether a boss must be defeated
            if current_level >= level_cap:

                print("\nYou have reached the level limit!")
                print("A powerful boss is waiting for you!")

                enemy = create_boss(level_cap)

            else:

                enemy = create_enemy(current_level)

            if enemy is None:
                print("\nUnable to create an enemy.")
                break

            # Start battle
            victory = start_battle(player, enemy)

            # ==================================
            # PLAYER DEFEAT
            # ==================================

            if player["hp"] <= 0:

                print("\n========================================")
                print("                GAME OVER")
                print("========================================")

                save_game(player)
                break

            # ==================================
            # FINAL BOSS VICTORY
            # ==================================

            if (
                enemy.get("is_boss", False)
                and enemy["name"] == "Ancient Demon King"
                and victory
                and enemy["hp"] <= 0
            ):

                print("\n========================================")
                print("           CONGRATULATIONS!")
                print("========================================")

                print("\nYou defeated the Ancient Demon King!")
                print("You saved the kingdom of Eldoria!")
                print("You completed Legends of the Forgotten Realm!")

                save_game(player)
                break

            # ==================================
            # BOSS VICTORY
            # ==================================

            if enemy.get("is_boss", False) and victory:

                print("\nA new part of Eldoria is now open!")
                print("Current Region:", player.get("current_region", "Village"))

            elif victory:

                print("\nYou are ready for your next adventure!")

            # Save progress after every battle
            save_game(player)

        else:

            print("\nInvalid option! Choose between 1 and 5.")

    # ======================================
    # GAME SUMMARY
    # ======================================

    print("\n========================================")
    print("              GAME SUMMARY")
    print("========================================")

    print("Character:", player["name"])
    print("Final Level:", player["level"])
    print("Region:", player.get("current_region", "Village"))
    print("Enemies Defeated:", player.get("enemies_defeated", 0))
    print("Bosses Defeated:", player.get("bosses_defeated", 0))
    print("Gold:", player["gold"])

    print("\nThank you for playing!")
    print("Legends of the Forgotten Realm")


# ==========================================
# RUN THE GAME
# ==========================================

if __name__ == "__main__":
    main()
