
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# BOSS CREATION SYSTEM
# ==========================================

boss_list = [
    {
        "name": "Goblin King", "level": 10,
        "hp": 1200, "attack": 65, "defense": 25,
        "experience": 500, "gold": 300,
        "skills": [
            {"name": "Royal Smash", "damage": 100},
            {"name": "Goblin Fury", "damage": 130}
        ],
        "special_attack": {"name": "King's Wrath", "damage": 180},
        "heal_amount": 100, "critical_chance": 15,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Goblin King's Crown", "rarity": "Rare"}
    },
    {
        "name": "Forest Guardian", "level": 20,
        "hp": 2500, "attack": 110, "defense": 45,
        "experience": 1000, "gold": 600,
        "skills": [
            {"name": "Nature Strike", "damage": 180},
            {"name": "Vine Crush", "damage": 220}
        ],
        "special_attack": {"name": "Forest Storm", "damage": 300},
        "heal_amount": 200, "critical_chance": 15,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Guardian's Heart", "rarity": "Rare"}
    },
    {
        "name": "Ancient Golem", "level": 30,
        "hp": 4500, "attack": 170, "defense": 75,
        "experience": 1800, "gold": 1000,
        "skills": [
            {"name": "Stone Crush", "damage": 250},
            {"name": "Earthquake", "damage": 320}
        ],
        "special_attack": {"name": "Titan's Fist", "damage": 450},
        "heal_amount": 300, "critical_chance": 15,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Ancient Core", "rarity": "Super Rare"}
    },
    {
        "name": "Vampire Lord", "level": 40,
        "hp": 6500, "attack": 230, "defense": 100,
        "experience": 2500, "gold": 1500,
        "skills": [
            {"name": "Blood Strike", "damage": 350},
            {"name": "Dark Drain", "damage": 400}
        ],
        "special_attack": {"name": "Blood Moon", "damage": 550},
        "heal_amount": 500, "critical_chance": 20,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Vampire Bloodstone", "rarity": "Super Rare"}
    },
    {
        "name": "Dragon Rider", "level": 50,
        "hp": 9000, "attack": 300, "defense": 130,
        "experience": 3500, "gold": 2200,
        "skills": [
            {"name": "Dragon Flame", "damage": 450},
            {"name": "Flame Slash", "damage": 500}
        ],
        "special_attack": {"name": "Inferno Storm", "damage": 700},
        "heal_amount": 600, "critical_chance": 20,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Dragon Rider's Blade", "rarity": "Epic"}
    },
    {
        "name": "Demon General", "level": 60,
        "hp": 12000, "attack": 380, "defense": 160,
        "experience": 4500, "gold": 3000,
        "skills": [
            {"name": "Demon Slash", "damage": 600},
            {"name": "Hellfire", "damage": 700}
        ],
        "special_attack": {"name": "Abyssal Destruction", "damage": 900},
        "heal_amount": 800, "critical_chance": 20,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Demon General's Seal", "rarity": "Epic"}
    },
    {
        "name": "Ice Titan", "level": 70,
        "hp": 16000, "attack": 460, "defense": 200,
        "experience": 5500, "gold": 4000,
        "skills": [
            {"name": "Frozen Strike", "damage": 750},
            {"name": "Blizzard", "damage": 850}
        ],
        "special_attack": {"name": "Absolute Zero", "damage": 1100},
        "heal_amount": 1000, "critical_chance": 25,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Titan's Frozen Core", "rarity": "Epic"}
    },
    {
        "name": "Shadow Emperor", "level": 80,
        "hp": 21000, "attack": 550, "defense": 240,
        "experience": 7000, "gold": 5000,
        "skills": [
            {"name": "Shadow Slash", "damage": 900},
            {"name": "Darkness Burst", "damage": 1000}
        ],
        "special_attack": {"name": "Eternal Darkness", "damage": 1300},
        "heal_amount": 1200, "critical_chance": 25,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Emperor's Shadow Orb", "rarity": "Mythical"}
    },
    {
        "name": "Celestial Dragon", "level": 90,
        "hp": 27000, "attack": 650, "defense": 280,
        "experience": 8500, "gold": 6500,
        "skills": [
            {"name": "Heavenly Flame", "damage": 1100},
            {"name": "Starfall", "damage": 1250}
        ],
        "special_attack": {"name": "Celestial Cataclysm", "damage": 1600},
        "heal_amount": 1500, "critical_chance": 25,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Celestial Dragon Scale", "rarity": "Mythical"}
    },
    {
        "name": "Ancient Demon King", "level": 100,
        "hp": 35000, "attack": 800, "defense": 350,
        "experience": 15000, "gold": 10000,
        "skills": [
            {"name": "Doom Strike", "damage": 1400},
            {"name": "Apocalypse", "damage": 1700}
        ],
        "special_attack": {"name": "World Ender", "damage": 2200},
        "heal_amount": 2000, "critical_chance": 30,
        "critical_damage": 2,
        "guaranteed_reward": {"name": "Ancient Demon's Heart", "rarity": "Legendary"}
    }
]


# ==========================================
# CREATE BOSS
# ==========================================

def create_boss(player_level):

    for boss in boss_list:

        if boss["level"] == player_level:

            new_boss = boss.copy()

            new_boss["skills"] = [
                skill.copy() for skill in boss["skills"]
            ]

            new_boss["special_attack"] = boss["special_attack"].copy()
            new_boss["guaranteed_reward"] = boss["guaranteed_reward"].copy()

            new_boss["max_hp"] = new_boss["hp"]
            new_boss["is_boss"] = True
            new_boss["turn_count"] = 0

            print("\n================================")
            print("          BOSS APPEARED!")
            print("================================")
            print("Boss:", new_boss["name"])
            print("Level:", new_boss["level"])
            print("HP:", new_boss["hp"])
            print("Attack:", new_boss["attack"])
            print("Defense:", new_boss["defense"])

            return new_boss

    return None
