# Weapons, Armor Defence & Battle Logic
import random
WEAPONS = {
    "fists": (3, 6),
    "iron sword": (7, 12),
    "steel blade": (13, 21),
    "dragon slayer": (24, 38)
}
ARMOR = {
    "cloth": 0,
    "leather": 3,
    "chainmail": 7,
    "dragon plate": 14,
    }
def fight_enemy(player, enemy):
    print(f"\n ENCOUNTER: {enemy['name']} (HP: {enemy['hp']})!")
    while enemy["hp"] > 0 and player["hp"] > 0:
        print(f"Your HP: {player['hp']}/{player['max_hp']} | Weapon: {player['weapon']} | Armor: {player['armor']}")
        action = input("Battle [attack / heal / scroll / run]: ").strip().lower() or "attack"

        if action == "attack":
            low, high = WEAPONS.get(player["weapon"], (3, 6))
            dmg = random.randint(low, high) + (player["level"] * 2)
            enemy["hp"] -= dmg
            print(f"You hit {enemy['name']} for {dmg} damage!")

        elif action == "heal":
            if "greater potion" in player["inventory"]:
                player["inventory"].remove("greater potion")
                player["hp"] = min(player["max_hp"], player["hp"] + 60)
                print("Used Greater Potion (+60 HP)!")
            elif "healing herb" in player["inventory"]:
                player["inventory"].remove("healing herb")
                player["hp"] = min(player["max_hp"], player["hp"] + 25)
                print("Used Healing Herb (+25 HP)!")
            else:
                print("No healing items left!")
                continue

        elif action == "scroll":
            if "magic scroll" in player["inventory"]:
                player["iventory"].remove("magic scroll")
                dmg = 45 + (player["level"] * 5)
                enemy["hp"] -= dmg
                print(f" Firball blasts {enemy['name']} for {dmg} damage!")
            else:
                print("You don't have a magic scroll!")
                continue
        elif action == "run":
            if random.random() < 0.5:
                print("You escaped!")
                return "ran"
            print("Escape failed!")
        else:
            print("Invalid battle command.")
            continue

        # Enemy counterattack
        if enemy["hp"] > 0:
            defense = ARMOR.get(player["armor"], 0)
            taken = max(1, enemy["damage"] - defense)
            player["hp"] -= taken
            print(f"{enemy['name']} strikes you for {taken} damage (blocked {defense})!")

    return "won" if player["hp"] > 0 else "lost"