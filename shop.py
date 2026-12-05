
# ==========================================
# WEAPON AND ARMOR SHOP
# ==========================================

from player import update_equipment_stats


def open_shop(player):

    weapons = {
        "1": {"name": "Iron Sword", "attack": 10, "price": 50},
        "2": {"name": "Steel Sword", "attack": 20, "price": 100},
        "3": {"name": "Legendary Sword", "attack": 35, "price": 200}
    }

    armors = {
        "1": {"name": "Iron Armor", "defense": 5, "price": 50},
        "2": {"name": "Steel Armor", "defense": 10, "price": 100},
        "3": {"name": "Dragon Armor", "defense": 20, "price": 200}
    }

    while True:

        print("\n================================")
        print("       WEAPON AND ARMOR SHOP")
        print("================================")

        print("Your Gold:", player["gold"])

        print("\n1. Buy Weapons")
        print("2. Buy Armor")
        print("3. Leave Shop")

        choice = input("Choose an option: ").strip()

        # ==================================
        # WEAPON SHOP
        # ==================================

        if choice == "1":

            print("\n--- WEAPONS ---")

            for key, weapon in weapons.items():

                print(
                    f"{key}. {weapon['name']} - "
                    f"+{weapon['attack']} Attack - "
                    f"{weapon['price']} Gold"
                )

            weapon_choice = input(
                "Choose a weapon (1-3): "
            ).strip()

            if weapon_choice in weapons:

                weapon = weapons[weapon_choice]

                if player["gold"] >= weapon["price"]:

                    # Deduct gold
                    player["gold"] -= weapon["price"]

                    # Replace old weapon bonus
                    player["weapon_bonus"] = weapon["attack"]
                    player["weapon"] = weapon["name"]

                    # Update total attack and defense
                    update_equipment_stats(player)

                    print("\nWeapon purchased successfully!")
                    print("Equipped:", player["weapon"])
                    print("New Attack:", player["attack"])
                    print("Remaining Gold:", player["gold"])

                else:

                    print("\nNot enough gold!")

            else:

                print("\nInvalid weapon choice!")

        # ==================================
        # ARMOR SHOP
        # ==================================

        elif choice == "2":

            print("\n--- ARMORS ---")

            for key, armor in armors.items():

                print(
                    f"{key}. {armor['name']} - "
                    f"+{armor['defense']} Defense - "
                    f"{armor['price']} Gold"
                )

            armor_choice = input(
                "Choose armor (1-3): "
            ).strip()

            if armor_choice in armors:

                armor = armors[armor_choice]

                if player["gold"] >= armor["price"]:

                    # Deduct gold
                    player["gold"] -= armor["price"]

                    # Replace old armor bonus
                    player["armor_bonus"] = armor["defense"]
                    player["armor"] = armor["name"]

                    # Update total attack and defense
                    update_equipment_stats(player)

                    print("\nArmor purchased successfully!")
                    print("Equipped:", player["armor"])
                    print("New Defense:", player["defense"])
                    print("Remaining Gold:", player["gold"])

                else:

                    print("\nNot enough gold!")

            else:

                print("\nInvalid armor choice!")

        # ==================================
        # LEAVE SHOP
        # ==================================

        elif choice == "3":

            print("\nLeaving the shop...")
            break

        else:

            print("\nInvalid choice! Try again.")
