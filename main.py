from map_data import create_world
from combat import fight_enemy, WEAPONS, ARMOR
from shop import open_shop
from save_system import save_game, load_game

GATE_KEYS = {
    "room_50": "bronze key",
    "room_100": "silver key",
    "room_150": "gold key",
    "room_200": "obsidian key"
}

rooms = create_world()
player = {
    "current_room": "room_1",
    "hp": 100,
    "max_hp": 100,
    "level": 1,
    "xp": 0,
    "weapon": "fists",
    "armor": "cloth",
    "gold": 25,
    "inventory": []
}
def gain_xp(amount):
    player["xp"] += amount
    while player["xp"] >= player["level"] * 50:
        player["xp"] -= player["level"] * 50
        player["level"] += 1
        player["max_hp"] += 20
        player["hp"] = player["max_hp"]
        print(f"LEVlevelEL UP! You are now level {player['level']} (Max HP: {player['max_hp']})!")

print("==== 200-ROOM MEGA DUNGEON ==== ")
print("Commads: go [north/south/east/west], get[item], equip[item], use [item], shop, stats, save, load, quit")

while player["hp"] > 0:
    room = rooms[player["current_room"]]
    exits = [d for d in ["north", "south", "east", "west"] if d in room]

    print("\n" + "=" * 55)
    print(f" {room['name']} | Exits: {', '.join(exits)}")
    print(room["description"])
    if room["shop"]:
        print(" A Travelling Merchant is camped here! (Type 'shop')")

    if room["items"]:
        print(f" Items: {', '.join(room['items'])}")

    if room["enemy"] and room["enemy"]["hp"] > 0:
        xp_reward = room["enemy"]["xp"]
        result = fight_enemy(player, room["enemy"])
        if result == "lost":
            print("You fell in battle. Game Over!")
            break
        elif result == "won":
            print(f" Defeated {room['enemy']['name']} (+{xp_reward} XP)!")
            gain_xp(xp_reward)
            if player["current_room"] == "room_200":
                print(" CONGRATULATIONS! YOU CONQURED ALL 200 ROOMS!")
                break
            room["enemy"] = None
        elif result == "ran":
            if "south" in room:
                player["current_room"] = room["south"]
            continue

    cmd = input("\n> ").strip().lower().split()
    if not cmd:
        continue

    verb, noun = cmd[0], " ".join(cmd[1:])
    if verb == "quit":
        break
    elif verb == "stats":
        print(f"Lv1 {player['level']} (XP: {player['XP']}/{player['level'] * 50} | HP: {player['max_hp']} | Gold: {player['gold']})")
        print(f"Weapon: {player['weapon']} | Armor: {player['armor']} | Bag: {player['inventory']}")
    elif verb == "shop":
        if room["shop"]:
            open_shop(player)
        else:
            print("No merchant in this room.")
    elif verb == "go":
        if noun in room:
            target = room[noun]
            if rooms[target].get("locked"):
                req_key = GATE_KEYS.get(target)
                if req_key not in player["inventory"]:
                    print(f" Gate locked! Find the '{req_key}' nearby first.")
                    continue
                rooms[target]["locked"] = False
                print(f" Unlocked the gate with {req_key}!")
            player["current_room"] = target
        else:
            print("No exit that way.")
    elif verb == "get":
        if noun in room["items"]:
            room["items"].remove(noun)
            if noun == "gold pouch":
                player["gold"] += 25
                print("Collected 25 gold!")
            else:
                player["inventory"].append(noun)
                print(f"Picked up {noun}. ")
        else:
            print("Item not found here.")
    elif verb == "equip":
        if noun in player["inventory"]:
            if noun in WEAPONS:
                player["weapon"] = noun
                print(f"Equiped weapon: {noun}")
            elif noun in ARMOR:
                player["armor"] = noun
                print(f"Equipped armor: {noun}")
            else:
                print("You can't equip that.")
        else:
                print("You don't have that item.")
    elif verb == "use":
        if noun == "healing herb" and noun in player["inventory"]:
            player["inventory"].remove(noun)
            player["hp"] = min(player["max_hp"], player["hp"] + 25)
            print(f"HP restored to {player['hp']}/{player['max_hp']}.")
        elif noun == "greater potion" and noun in player["inventory"]:
            player["inventory"].remove(noun)
            player["hp"] = min(player["max_hp"], player["hp"] + 60)
            print(f"HP restored to {player['hp']}/{player['max_hp']}.")
        else:
            print("Cannot use that.")
    elif verb == "save":
        save_game(player, rooms)
    elif verb == "load":
        p, r = load_game()
        if p:
            player, rooms = p, r
    else:
        print("Unknown command.")