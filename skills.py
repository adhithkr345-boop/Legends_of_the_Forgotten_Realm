
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# CHARACTER SKILL SYSTEM
# ==========================================

skills = {

    "Warrior": [
        {"name": "Power Strike", "damage": 40, "mana": 10, "level": 1},
        {"name": "Shield Bash", "damage": 25, "mana": 5, "level": 1},
        {"name": "Whirlwind Attack", "damage": 65, "mana": 15, "level": 5},
        {"name": "Earth Shatter", "damage": 100, "mana": 25, "level": 10},
        {"name": "Titan Smash", "damage": 150, "mana": 35, "level": 15},
        {"name": "Berserker Rage", "damage": 200, "mana": 45, "level": 20},
        {"name": "Dragon Slayer", "damage": 300, "mana": 55, "level": 30},
        {"name": "Legendary Blade", "damage": 450, "mana": 70, "level": 40},
        {"name": "God of War", "damage": 650, "mana": 85, "level": 50},
        {"name": "Eldoria's Final Strike", "damage": 1000, "mana": 100, "level": 100}
    ],

    "Mage": [
        {"name": "Fireball", "damage": 50, "mana": 20, "level": 1},
        {"name": "Lightning Bolt", "damage": 40, "mana": 15, "level": 1},
        {"name": "Ice Storm", "damage": 70, "mana": 25, "level": 5},
        {"name": "Meteor Shower", "damage": 120, "mana": 40, "level": 10},
        {"name": "Arcane Explosion", "damage": 170, "mana": 50, "level": 15},
        {"name": "Inferno", "damage": 230, "mana": 60, "level": 20},
        {"name": "Dark Nova", "damage": 350, "mana": 75, "level": 30},
        {"name": "Celestial Storm", "damage": 500, "mana": 90, "level": 40},
        {"name": "Time Collapse", "damage": 700, "mana": 100, "level": 50},
        {"name": "Ultimate Arcane", "damage": 1000, "mana": 120, "level": 100}
    ],

    "Archer": [
        {"name": "Arrow Rain", "damage": 35, "mana": 10, "level": 1},
        {"name": "Piercing Shot", "damage": 45, "mana": 15, "level": 1},
        {"name": "Multi Shot", "damage": 70, "mana": 20, "level": 5},
        {"name": "Explosive Arrow", "damage": 120, "mana": 30, "level": 10},
        {"name": "Eagle Eye", "damage": 170, "mana": 40, "level": 15},
        {"name": "Storm Arrows", "damage": 230, "mana": 50, "level": 20},
        {"name": "Dragon Arrow", "damage": 350, "mana": 65, "level": 30},
        {"name": "Heavenly Volley", "damage": 500, "mana": 80, "level": 40},
        {"name": "Phantom Barrage", "damage": 700, "mana": 95, "level": 50},
        {"name": "Arrow of Eternity", "damage": 1000, "mana": 120, "level": 100}
    ],

    "Assassin": [
        {"name": "Shadow Strike", "damage": 55, "mana": 20, "level": 1},
        {"name": "Poison Attack", "damage": 35, "mana": 10, "level": 1},
        {"name": "Backstab", "damage": 80, "mana": 25, "level": 5},
        {"name": "Venom Storm", "damage": 125, "mana": 35, "level": 10},
        {"name": "Phantom Slash", "damage": 180, "mana": 45, "level": 15},
        {"name": "Death Mark", "damage": 250, "mana": 55, "level": 20},
        {"name": "Nightmare Blade", "damage": 370, "mana": 70, "level": 30},
        {"name": "Shadow Execution", "damage": 520, "mana": 85, "level": 40},
        {"name": "Silent Reaper", "damage": 720, "mana": 100, "level": 50},
        {"name": "Death's Final Dance", "damage": 1000, "mana": 120, "level": 100}
    ]
}


# ==========================================
# GET UNLOCKED SKILLS
# ==========================================

def get_skills(player_class, player_level=1):

    class_skills = skills.get(player_class, [])

    unlocked_skills = []

    for skill in class_skills:

        if skill["level"] <= player_level:
            unlocked_skills.append(skill)

    return unlocked_skills


# ==========================================
# DISPLAY SKILLS
# ==========================================

def show_skills(player):

    player_class = player["class"]
    player_level = player["level"]

    available_skills = get_skills(
        player_class,
        player_level
    )

    print("\n================================")
    print("         YOUR SKILLS")
    print("================================")

    if not available_skills:
        print("No skills available.")
        return

    for index, skill in enumerate(available_skills, start=1):

        print("\n", index, ".", skill["name"])
        print("Damage:", skill["damage"])
        print("Mana Cost:", skill["mana"])
        print("Unlocked at Level:", skill["level"])


# ==========================================
# NEXT SKILL INFORMATION
# ==========================================

def show_locked_skills(player):

    player_class = player["class"]
    player_level = player["level"]

    print("\n========== LOCKED SKILLS ==========")

    for skill in skills.get(player_class, []):

        if skill["level"] > player_level:

            print(
                skill["name"],
                "- Unlocks at Level",
                skill["level"]
            )
