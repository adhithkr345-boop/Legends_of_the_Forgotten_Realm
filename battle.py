
# ==========================================
# LEGENDS OF THE FORGOTTEN REALM
# COMPLETE BATTLE SYSTEM
# ==========================================

import random

from player import (
    show_stats,
    check_level_up,
    unlock_next_region
)

from skills import get_skills


# ==========================================
# PASSIVE ABILITY BONUSES
# ==========================================

def get_passive_bonus(player):

    passives = player.get("unlocked_passives", [])

    # Each unlocked passive improves combat
    damage_bonus = min(len(passives) * 0.02, 0.30)
    defense_bonus = min(len(passives) * 0.01, 0.20)

    return damage_bonus, defense_bonus


# ==========================================
# PLAYER NORMAL ATTACK
# ==========================================

def player_attack(player, enemy):

    print("\nYou attacked", enemy["name"])

    damage = player["attack"] - enemy["defense"]

    damage = max(1, damage)

    damage_bonus, defense_bonus = get_passive_bonus(player)

    damage = int(damage * (1 + damage_bonus))
    damage = max(1, damage)

    if random.randint(1, 100) <= player.get("critical_chance", 10):

        damage = int(
            damage * player.get("critical_damage", 2)
        )

        print("CRITICAL HIT!")

    enemy["hp"] -= damage
    enemy["hp"] = max(0, enemy["hp"])

    print("You dealt", damage, "damage!")
    print(enemy["name"], "HP:", enemy["hp"], "/", enemy["max_hp"])


# ==========================================
# PLAYER USE SKILL
# ==========================================

def player_use_skill(player, enemy):

    available_skills = get_skills(
        player["class"],
        player["level"]
    )

    if not available_skills:

        print("\nYou have no skills available!")
        return

    print("\n========== YOUR SKILLS ==========")

    for index, skill in enumerate(available_skills, start=1):

        print(
            str(index) + ".",
            skill["name"],
            "| Damage:", skill["damage"],
            "| Mana:", skill["mana"]
        )

    print("0. Back")

    try:
        choice = int(input("\nChoose a skill: "))

    except ValueError:

        print("Please enter a valid number.")
        return

    if choice == 0:
        return

    if choice < 1 or choice > len(available_skills):

        print("Invalid skill choice!")
        return

    selected_skill = available_skills[choice - 1]

    if player["mana"] < selected_skill["mana"]:

        print("\nNot enough mana!")
        return

    player["mana"] -= selected_skill["mana"]

    weapon_bonus = player.get("weapon_bonus", 0)

    damage = (
        selected_skill["damage"]
        + weapon_bonus
        - enemy["defense"]
    )

    damage = max(1, damage)

    damage_bonus, defense_bonus = get_passive_bonus(player)

    damage = int(damage * (1 + damage_bonus))

    if random.randint(1, 100) <= player.get("critical_chance", 10):

        damage = int(
            damage * player.get("critical_damage", 2)
        )

        print("CRITICAL SKILL HIT!")

    enemy["hp"] -= damage
    enemy["hp"] = max(0, enemy["hp"])

    print("\nYou used", selected_skill["name"] + "!")
    print("Damage dealt:", damage)
    print("Remaining mana:", player["mana"])

    print(
        enemy["name"],
        "HP:",
        enemy["hp"],
        "/",
        enemy["max_hp"]
    )


# ==========================================
# PLAYER HEALING
# ==========================================

def player_heal(player):

    mana_cost = 15

    if player["mana"] < mana_cost:

        print("\nNot enough mana to heal!")
        return

    if player["hp"] >= player["max_hp"]:

        print("\nYour HP is already full!")
        return

    player["mana"] -= mana_cost

    healing = int(player["max_hp"] * 0.30)

    old_hp = player["hp"]

    player["hp"] = min(
        player["max_hp"],
        player["hp"] + healing
    )

    actual_healing = player["hp"] - old_hp

    print("\nYou used Healing!")
    print("HP restored:", actual_healing)

    print(
        "Current HP:",
        player["hp"],
        "/",
        player["max_hp"]
    )

    print("Remaining mana:", player["mana"])


# ==========================================
# USE HEALTH POTION
# ==========================================

def use_potion(player):

    if player.get("potions", 0) <= 0:

        print("\nYou have no health potions!")
        return

    if player["hp"] >= player["max_hp"]:

        print("\nYour HP is already full!")
        return

    healing = 50

    old_hp = player["hp"]

    player["hp"] = min(
        player["max_hp"],
        player["hp"] + healing
    )

    actual_healing = player["hp"] - old_hp

    player["potions"] -= 1

    print("\nYou used a Health Potion!")
    print("HP restored:", actual_healing)

    print(
        "Remaining HP:",
        player["hp"],
        "/",
        player["max_hp"]
    )

    print("Potions remaining:", player["potions"])


# ==========================================
# NORMAL ENEMY ATTACK
# ==========================================

def enemy_attack(player, enemy, defending=False):

    damage = enemy["attack"] - player["defense"]

    damage = max(1, damage)

    passive_damage, defense_bonus = get_passive_bonus(player)

    damage = max(
        1,
        int(damage * (1 - defense_bonus))
    )

    if defending:

        damage = max(1, damage // 2)

        print("\nYour defense reduced the damage!")

    player["hp"] -= damage
    player["hp"] = max(0, player["hp"])

    print("\n", enemy["name"], "attacked you!")

    print("You received", damage, "damage.")

    print(
        "Your HP:",
        player["hp"],
        "/",
        player["max_hp"]
    )


# ==========================================
# BOSS ATTACK
# ==========================================

def boss_attack(
    player,
    boss,
    defending=False,
    attack_name="Basic Attack",
    base_damage=None
):

    if base_damage is None:
        base_damage = boss["attack"]

    damage = base_damage - player["defense"]

    damage = max(1, damage)

    passive_damage, defense_bonus = get_passive_bonus(player)

    damage = max(
        1,
        int(damage * (1 - defense_bonus))
    )

    if random.randint(
        1,
        100
    ) <= boss.get("critical_chance", 10):

        damage = int(
            damage * boss.get("critical_damage", 2)
        )

        print("\nBOSS CRITICAL HIT!")

    if defending:

        damage = max(1, damage // 2)

        print("\nYour defense reduced the boss damage!")

    player["hp"] -= damage
    player["hp"] = max(0, player["hp"])

    print("\n", boss["name"], "used", attack_name + "!")

    print("You received", damage, "damage.")

    print(
        "Your HP:",
        player["hp"],
        "/",
        player["max_hp"]
    )


# ==========================================
# BOSS TURN
# ==========================================

def boss_take_turn(player, boss, defending=False):

    boss["turn_count"] = boss.get("turn_count", 0) + 1

    # Boss healing
    if (
        boss["hp"] <= boss["max_hp"] // 2
        and not boss.get("healed", False)
    ):

        healing = boss.get("heal_amount", 0)

        if healing > 0:

            old_hp = boss["hp"]

            boss["hp"] = min(
                boss["max_hp"],
                boss["hp"] + healing
            )

            actual_healing = boss["hp"] - old_hp

            boss["healed"] = True

            print("\n", boss["name"], "used healing!")

            print("Boss recovered", actual_healing, "HP.")

            print(
                "Boss HP:",
                boss["hp"],
                "/",
                boss["max_hp"]
            )

            return

    # Special attack every 3 turns
    if boss["turn_count"] % 3 == 0:

        special = boss.get("special_attack", {})

        if special:

            boss_attack(
                player,
                boss,
                defending,
                special.get("name", "Special Attack"),
                special.get("damage", boss["attack"])
            )

            return

    # Random boss skill
    boss_skills = boss.get("skills", [])

    if boss_skills and random.randint(1, 100) <= 35:

        selected_skill = random.choice(boss_skills)

        boss_attack(
            player,
            boss,
            defending,
            selected_skill["name"],
            selected_skill["damage"]
        )

    else:

        boss_attack(
            player,
            boss,
            defending,
            "Basic Attack",
            boss["attack"]
        )


# ==========================================
# LOOT RARITY SYSTEM
# ==========================================

def drop_loot(player, enemy):

    # Bosses already have guaranteed special rewards
    if enemy.get("is_boss", False):
        return

    # 30% chance of receiving normal enemy loot
    if random.randint(1, 100) > 30:

        print("\nNo extra loot dropped this time.")
        return

    rarity_roll = random.uniform(0, 100)

    if rarity_roll < 50:
        rarity = "Common"

    elif rarity_roll < 75:
        rarity = "Uncommon"

    elif rarity_roll < 90:
        rarity = "Rare"

    elif rarity_roll < 96:
        rarity = "Super Rare"

    elif rarity_roll < 99:
        rarity = "Epic"

    elif rarity_roll < 99.9:
        rarity = "Mythical"

    else:
        rarity = "Legendary"

    item = {
        "name": enemy["name"] + " Treasure",
        "rarity": rarity,
        "type": "Loot"
    }

    player.setdefault("inventory", []).append(item)

    print("\n================================")
    print("             LOOT DROP!")
    print("================================")

    print("Item:", item["name"])
    print("Rarity:", rarity)


# ==========================================
# BATTLE REWARDS
# ==========================================

def give_battle_rewards(player, enemy):

    print("\n========== BATTLE REWARDS ==========")

    player["experience"] += enemy["experience"]
    player["gold"] += enemy["gold"]

    print("Experience gained:", enemy["experience"])
    print("Gold earned:", enemy["gold"])

    # Boss rewards
    if enemy.get("is_boss", False):

        player["bosses_defeated"] = (
            player.get("bosses_defeated", 0) + 1
        )

        reward = enemy.get("guaranteed_reward")

        if reward:

            player.setdefault("inventory", []).append(
                reward.copy()
            )

            print("\nSPECIAL BOSS REWARD!")

            print("Item received:", reward["name"])

            print(
                "Rarity:",
                reward.get("rarity", "Unknown")
            )

        player.setdefault(
            "defeated_bosses", []
        ).append(enemy["name"])

        # Unlock next level cap
        old_cap = player.get("unlocked_level_cap", 10)

        if old_cap < 100:

            player["unlocked_level_cap"] = min(
                old_cap + 10,
                100
            )

            print("\nBOSS DEFEATED!")

            print("Previous level cap:", old_cap)

            print(
                "New level cap:",
                player["unlocked_level_cap"]
            )

        else:

            print("\nTHE FINAL BOSS HAS BEEN DEFEATED!")

            print("You saved Eldoria!")

        # Unlock next region
        unlock_next_region(player)

    else:

        player["enemies_defeated"] = (
            player.get("enemies_defeated", 0) + 1
        )

        # Normal enemy loot
        drop_loot(player, enemy)

    # Apply level-ups after boss cap unlock
    check_level_up(player)

    print("\nYour current gold:", player["gold"])


# ==========================================
# START BATTLE
# ==========================================

def start_battle(player, enemy):

    is_boss = enemy.get("is_boss", False)

    enemy.setdefault("max_hp", enemy["hp"])

    if is_boss:

        enemy.setdefault("turn_count", 0)

        print("\n================================")
        print("          BOSS BATTLE")
        print("================================")

    else:

        print("\n================================")
        print("          BATTLE START")
        print("================================")

    print(player["name"], "VS", enemy["name"])

    defending = False

    # Battle loop
    while player["hp"] > 0 and enemy["hp"] > 0:

        print("\n--------------------------------")

        print(
            player["name"],
            "HP:",
            player["hp"],
            "/",
            player["max_hp"]
        )

        print(
            "Mana:",
            player["mana"],
            "/",
            player["max_mana"]
        )

        print(
            enemy["name"],
            "HP:",
            enemy["hp"],
            "/",
            enemy["max_hp"]
        )

        print("--------------------------------")

        print("\nChoose your action:")

        print("1. Normal Attack")
        print("2. Use Skill")
        print("3. Heal")
        print("4. Use Health Potion")
        print("5. Defend")
        print("6. View Player Stats")

        if not is_boss:
            print("7. Run Away")

        try:

            choice = int(input("\nEnter your choice: "))

        except ValueError:

            print("\nPlease enter a valid number.")
            continue

        # Player turn
        if choice == 1:

            player_attack(player, enemy)

        elif choice == 2:

            player_use_skill(player, enemy)

        elif choice == 3:

            player_heal(player)

        elif choice == 4:

            use_potion(player)

        elif choice == 5:

            print("\nYou are defending against the next attack!")

            defending = True

        elif choice == 6:

            show_stats(player)

            continue

        elif choice == 7 and not is_boss:

            print("\nYou escaped from the battle!")

            return False

        else:

            print("\nInvalid choice!")

            continue

        # Check enemy defeat
        if enemy["hp"] <= 0:
            break

        # Enemy turn
        if is_boss:

            boss_take_turn(
                player,
                enemy,
                defending
            )

        else:

            enemy_attack(
                player,
                enemy,
                defending
            )

        defending = False

    # ======================================
    # BATTLE RESULT
    # ======================================

    if player["hp"] <= 0:

        print("\n================================")
        print("             GAME OVER")
        print("================================")

        print("You were defeated by", enemy["name"])

        return False

    if enemy["hp"] <= 0:

        print("\n================================")
        print("          ENEMY DEFEATED!")
        print("================================")

        print("You defeated", enemy["name"])

        give_battle_rewards(player, enemy)

        return True

    return False
