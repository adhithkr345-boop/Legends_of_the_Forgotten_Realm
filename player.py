
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# PLAYER SYSTEM
# ==========================================

# ==========================================
# GAME REGIONS
# ==========================================

REGIONS = [
    "Village",
    "Forest",
    "Cave",
    "Desert",
    "Ruins",
    "Castle",
    "Volcano",
    "Frozen Mountain",
    "Sky Temple",
    "Demon Realm"
]


# ==========================================
# CREATE PLAYER
# ==========================================

def create_player():

    print("================================")
    print(" LEGENDS OF THE FORGOTTEN REALM")
    print("================================")

    name = input("Enter your character name: ").strip()

    if not name:
        print("Character name cannot be empty!")
        return None

    print("\nChoose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Assassin")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        character_class = "Warrior"
        hp, mana, attack, defense = 150, 30, 20, 15

    elif choice == "2":
        character_class = "Mage"
        hp, mana, attack, defense = 100, 150, 25, 5

    elif choice == "3":
        character_class = "Archer"
        hp, mana, attack, defense = 120, 80, 18, 10

    elif choice == "4":
        character_class = "Assassin"
        hp, mana, attack, defense = 90, 80, 30, 5

    else:
        print("Invalid choice! Please run the program again.")
        return None

    player = {

        "name": name,
        "class": character_class,

        "level": 1,
        "experience": 0,

        "hp": hp,
        "max_hp": hp,

        "mana": mana,
        "max_mana": mana,

        "base_attack": attack,
        "base_defense": defense,

        "weapon_bonus": 0,
        "armor_bonus": 0,

        "attack": attack,
        "defense": defense,

        "gold": 100,

        "critical_chance": 10,
        "critical_damage": 2,

        "weapon": "Wooden Sword",
        "armor": "Basic Armor",

        "potions": 3,
        "inventory": [],

        "bosses_defeated": 0,
        "enemies_defeated": 0,
        "defeated_bosses": [],

        "unlocked_level_cap": 10,

        # Region progression
        "current_region": "Village",
        "unlocked_regions": ["Village"],

        # Skill progression
        "unlocked_skill_levels": [],
        "unlocked_passives": [],

        # Save system
        "game_started": True
    }

    print("\nCharacter created successfully!")

    print("\nName:", player["name"])
    print("Class:", player["class"])
    print("HP:", player["hp"])
    print("Mana:", player["mana"])
    print("Attack:", player["attack"])
    print("Defense:", player["defense"])
    print("Current Level Cap:", player["unlocked_level_cap"])
    print("Starting Region:", player["current_region"])

    return player


# ==========================================
# PLAYER STATISTICS
# ==========================================

def show_stats(player):

    print("\n================================")
    print("       PLAYER STATISTICS")
    print("================================")

    print("\n--- Character Information ---")
    print("Name:", player["name"])
    print("Class:", player["class"])
    print("Level:", player["level"])

    print("\n--- Health and Mana ---")
    print("HP:", player["hp"], "/", player["max_hp"])
    print("Mana:", player["mana"], "/", player["max_mana"])

    print("\n--- Combat Statistics ---")
    print("Attack:", player["attack"])
    print("Defense:", player["defense"])
    print("Critical Chance:", player["critical_chance"], "%")
    print("Critical Damage:", player["critical_damage"], "x")

    print("\n--- Equipment ---")
    print("Weapon:", player["weapon"])
    print("Armor:", player["armor"])

    print("\n--- Inventory ---")
    print("Potions:", player["potions"])
    print("Items:", player["inventory"])

    print("\n--- Game Progress ---")
    print("Gold:", player["gold"])
    print("Experience:", player["experience"])
    print("Enemies Defeated:", player["enemies_defeated"])
    print("Bosses Defeated:", player["bosses_defeated"])
    print("Level Cap:", player["unlocked_level_cap"])

    print("\n--- Region Progress ---")
    print("Current Region:", player.get("current_region", "Village"))

    for region in player.get("unlocked_regions", ["Village"]):
        print("Unlocked:", region)

    print("\n--- Skill Progress ---")

    skills = player.get("unlocked_skill_levels", [])

    if skills:
        for level in skills:
            print("Skill unlocked at Level", level)
    else:
        print("No special skills unlocked yet.")

    print("\n--- Passive Abilities ---")

    passives = player.get("unlocked_passives", [])

    if passives:
        for passive in passives:
            print("-", passive)
    else:
        print("No passive abilities unlocked yet.")

    print("\n--- Defeated Bosses ---")

    defeated = player.get("defeated_bosses", [])

    if defeated:
        for boss in defeated:
            print("-", boss)
    else:
        print("No bosses defeated yet.")

    print("\n================================")


# ==========================================
# SKILL AND PASSIVE UNLOCK SYSTEM
# ==========================================

def unlock_level_features(player):

    level = player["level"]

    # Unlock a new skill slot every 5 levels
    if level % 5 == 0:

        if level not in player["unlocked_skill_levels"]:

            player["unlocked_skill_levels"].append(level)

            print("\n================================")
            print("       NEW SKILL UNLOCKED!")
            print("================================")

            print("You reached Level", level)
            print("A new skill slot is now available!")

    # Unlock passive ability every 5 levels
    passive_rewards = {

        5: "Warrior's Spirit",
        10: "Improved Strength",
        15: "Mana Recovery",
        20: "Iron Will",
        25: "Critical Focus",
        30: "Greater Vitality",
        35: "Combat Mastery",
        40: "Magic Resistance",
        45: "Deadly Precision",
        50: "Legendary Power",
        55: "Battle Hardened",
        60: "Ancient Protection",
        65: "Shadow Mastery",
        70: "Titan Strength",
        75: "Dragon Heart",
        80: "Demon Resistance",
        85: "Celestial Power",
        90: "Immortal Spirit",
        95: "Ultimate Warrior",
        100: "Champion of Eldoria"
    }

    if level in passive_rewards:

        passive = passive_rewards[level]

        if passive not in player["unlocked_passives"]:

            player["unlocked_passives"].append(passive)

            print("\nNEW PASSIVE ABILITY!")
            print("Unlocked:", passive)


# ==========================================
# LEVEL UP SYSTEM
# ==========================================

def check_level_up(player):

    required_xp = player["level"] * 100

    while (
        player["experience"] >= required_xp
        and player["level"] < player["unlocked_level_cap"]
        and player["level"] < 100
    ):

        player["experience"] -= required_xp
        player["level"] += 1

        print("\n================================")
        print("             LEVEL UP!")
        print("================================")

        print("Congratulations!")
        print("You reached Level", player["level"])

        player["max_hp"] += 20
        player["max_mana"] += 10

        player["base_attack"] += 5
        player["base_defense"] += 2

        update_equipment_stats(player)

        player["hp"] = player["max_hp"]
        player["mana"] = player["max_mana"]

        print("Maximum HP increased!")
        print("Maximum Mana increased!")
        print("Attack increased!")
        print("Defense increased!")
        print("Your HP and Mana have been restored!")

        # Unlock level-based features
        unlock_level_features(player)

        required_xp = player["level"] * 100

    # Level cap message
    if player["level"] == player["unlocked_level_cap"]:

        if player["level"] < 100:

            print("\n================================")
            print("             LEVEL CAP!")
            print("================================")

            print("You reached Level", player["level"])
            print("Defeat the region boss to unlock the next levels!")

        elif player["level"] == 100:

            print("\nCongratulations!")
            print("You reached the maximum level!")


# ==========================================
# REGION UNLOCK SYSTEM
# ==========================================

def unlock_next_region(player):

    current_region = player.get("current_region", "Village")

    if current_region not in REGIONS:
        return

    current_index = REGIONS.index(current_region)

    if current_index + 1 >= len(REGIONS):
        print("\nAll regions have been unlocked!")
        return

    next_region = REGIONS[current_index + 1]

    if next_region not in player["unlocked_regions"]:

        player["unlocked_regions"].append(next_region)

        print("\n================================")
        print("        NEW REGION UNLOCKED!")
        print("================================")

        print("Welcome to:", next_region)

    player["current_region"] = next_region


# ==========================================
# EQUIPMENT STAT UPDATE
# ==========================================

def update_equipment_stats(player):

    player["attack"] = (
        player["base_attack"] + player["weapon_bonus"]
    )

    player["defense"] = (
        player["base_defense"] + player["armor_bonus"]
    )
