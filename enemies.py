
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# ENEMY CREATION SYSTEM
# ==========================================

import random


# ==========================================
# ENEMY DATABASE
# 25 ENEMIES IN 5 LEVEL RANGES
# ==========================================

enemy_groups = {

    # LEVEL 1 - 10
    "1-10": {
        "min_level": 1,
        "enemies": [
            {"name": "Goblin", "hp": 50, "attack": 10, "defense": 3, "experience": 20, "gold": 10},
            {"name": "Wolf", "hp": 60, "attack": 15, "defense": 4, "experience": 25, "gold": 12},
            {"name": "Slime", "hp": 40, "attack": 8, "defense": 2, "experience": 15, "gold": 8},
            {"name": "Zombie", "hp": 70, "attack": 12, "defense": 5, "experience": 30, "gold": 15},
            {"name": "Skeleton", "hp": 55, "attack": 14, "defense": 4, "experience": 25, "gold": 12}
        ],
        "hp_scale": 10,
        "attack_scale": 2,
        "defense_scale": 1
    },

    # LEVEL 11 - 20
    "11-20": {
        "min_level": 11,
        "enemies": [
            {"name": "Orc", "hp": 180, "attack": 30, "defense": 12, "experience": 80, "gold": 40},
            {"name": "Bandit", "hp": 150, "attack": 35, "defense": 10, "experience": 75, "gold": 45},
            {"name": "Troll", "hp": 250, "attack": 32, "defense": 18, "experience": 100, "gold": 50},
            {"name": "Dark Archer", "hp": 160, "attack": 40, "defense": 8, "experience": 90, "gold": 45},
            {"name": "Giant Spider", "hp": 200, "attack": 36, "defense": 14, "experience": 95, "gold": 50}
        ],
        "hp_scale": 15,
        "attack_scale": 3,
        "defense_scale": 2
    },

    # LEVEL 21 - 30
    "21-30": {
        "min_level": 21,
        "enemies": [
            {"name": "Vampire", "hp": 350, "attack": 55, "defense": 22, "experience": 180, "gold": 90},
            {"name": "Werewolf", "hp": 400, "attack": 60, "defense": 20, "experience": 200, "gold": 100},
            {"name": "Necromancer", "hp": 300, "attack": 70, "defense": 15, "experience": 220, "gold": 110},
            {"name": "Ice Golem", "hp": 500, "attack": 55, "defense": 35, "experience": 230, "gold": 120},
            {"name": "Fire Demon", "hp": 380, "attack": 75, "defense": 25, "experience": 240, "gold": 125}
        ],
        "hp_scale": 20,
        "attack_scale": 4,
        "defense_scale": 2
    },

    # LEVEL 31 - 40
    "31-40": {
        "min_level": 31,
        "enemies": [
            {"name": "Sand Wraith", "hp": 600, "attack": 85, "defense": 35, "experience": 350, "gold": 180},
            {"name": "Ruins Guardian", "hp": 800, "attack": 75, "defense": 50, "experience": 380, "gold": 200},
            {"name": "Cursed Knight", "hp": 700, "attack": 95, "defense": 40, "experience": 400, "gold": 210},
            {"name": "Stone Beast", "hp": 900, "attack": 80, "defense": 60, "experience": 420, "gold": 220},
            {"name": "Shadow Stalker", "hp": 550, "attack": 110, "defense": 30, "experience": 430, "gold": 230}
        ],
        "hp_scale": 25,
        "attack_scale": 5,
        "defense_scale": 3
    },

    # LEVEL 41 - 100
    "41-100": {
        "min_level": 41,
        "enemies": [
            {"name": "Lava Dragon", "hp": 1100, "attack": 130, "defense": 65, "experience": 600, "gold": 300},
            {"name": "Frost Wyrm", "hp": 1200, "attack": 125, "defense": 75, "experience": 650, "gold": 320},
            {"name": "Sky Harpy", "hp": 900, "attack": 150, "defense": 50, "experience": 620, "gold": 310},
            {"name": "Demon Hound", "hp": 1050, "attack": 145, "defense": 60, "experience": 680, "gold": 340},
            {"name": "Chaos Knight", "hp": 1400, "attack": 140, "defense": 85, "experience": 750, "gold": 380}
        ],
        "hp_scale": 30,
        "attack_scale": 6,
        "defense_scale": 3
    }
}


# ==========================================
# SELECT ENEMY GROUP
# ==========================================

def get_enemy_group(player_level):

    if player_level <= 10:
        return enemy_groups["1-10"]

    elif player_level <= 20:
        return enemy_groups["11-20"]

    elif player_level <= 30:
        return enemy_groups["21-30"]

    elif player_level <= 40:
        return enemy_groups["31-40"]

    else:
        return enemy_groups["41-100"]


# ==========================================
# CREATE RANDOM ENEMY
# ==========================================

def create_enemy(player_level):

    # Keep player level within the game limit
    player_level = max(1, min(player_level, 100))

    # Select the correct enemy group
    group = get_enemy_group(player_level)

    # Select a random enemy
    enemy = random.choice(group["enemies"]).copy()

    # Calculate level difference within the group
    level_difference = player_level - group["min_level"]

    # Scale enemy statistics
    enemy["hp"] += level_difference * group["hp_scale"]

    enemy["attack"] += level_difference * group["attack_scale"]

    enemy["defense"] += level_difference * group["defense_scale"]

    # Add enemy level
    enemy["level"] = player_level

    # Display enemy information
    print("\n================================")
    print("          ENEMY APPEARED!")
    print("================================")

    print("Enemy Name:", enemy["name"])
    print("Enemy Level:", enemy["level"])
    print("Enemy HP:", enemy["hp"])
    print("Enemy Attack:", enemy["attack"])
    print("Enemy Defense:", enemy["defense"])

    print("================================")

    return enemy
