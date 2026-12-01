import random
ZONES = {1: ("Goblin Caves", ["Giant Rat", "Cave Goblin", "Bat Swarm"]),
         2: ("Sunken Crypt", ["Skeleton Warrior", "Zombie Guard", "Crypt Ghou "]),
         3: ("Molten Foundry", ["Fire Elemental", "Iron Construct", "Magma Hound"]),
         4: ("Obsidian Citadel", ["Shadow Knight", "Void Sorcerer", "Chaos Wyvern"])
         }
LOOT_TABLE = [
    "healing herb", "greater potion", "gold pouch", "iron sword",
    "steel blade", "leather armor", "chainmail", "magic scroll"
]
def create_world():
    rooms = {}
    for i in range(1, 201):
        zone_num = (i - 1) // 50 + 1
        zone_name, zone_enemies = ZONES[zone_num]
        room_id = f"room_{i}"

        rooms[room_id] = {
            "id": i,
            "name": f"[{zone_name}] Room {i}/200",
            "description": f"You are in section {i} of the {zone_name}.",
            "items": [],
            "enemy": None,
            "shop": (i % 25 == 0 and i < 200),
            "locked": (i in [50, 100, 150, 200]),
        }
        if i > 1:
            rooms[room_id]["south"] = f"room_{i - 1}"
        if i < 200:
            rooms[room_id]["north"] = f"room_{i + 1}"

        # Add secret east/west treasure rooms every rooms every 5th room
        if i % 5 == 0 and i < 200:
            secret_id = f"secret_{i}"
            rooms[room_id]["east"] = secret_id
            rooms[secret_id] = {
                "id": i,
                "name": f"Secret Vault ({zone_name})",
                "description": "A hidden alcove glittering with forgotten loot!",
                "items": [random.choice(LOOT_TABLE), "gold pouch"],
                "enemy": None,
                "shop": False,
                "locked": False,
                "west": room_id
            }
        # populate regular rooms with loot and scaled enemies
        if i > 1 and i not in {50, 100, 150, 200}:
            if random.random() < 0.55:
                rooms[room_id]["items"].append(random.choice(LOOT_TABLE))
            if random.random() < 0.45:
                enemy_name = random.choice(zone_enemies)
                rooms[room_id]["enemy"] = {
                    "name" : enemy_name,
                    "hp": 15 + (i // 3),
                    "damage": 4 + (i // 12),
                    "xp": 15 + (i // 2)
                }
    # Place Zone Keys 5 rooms before each locked Boss Gate
    rooms["room_45"]["items"].append("bronze key")
    rooms["room_95"]["items"].append("silver key")
    rooms["room_145"]["items"].append("gold key")
    rooms["room_195"]["items"].append("obsidian key")

    # Zone Bosses (Rooms 50, 100, 150, 200)
    bosses = {
        50: {"name": "Goblin Warlord", "hp":80, "damage":12, "xp":100},
        100: {"name": "Lich King", "hp":140, "damage":18, "xp":200},
        150: {"name": "Inferno Titan", "hp":210, "damage":25, "xp":350},
        200: {"name": "Emperor Dragon", "hp":320, "damage":34, "xp":1000}
    }
    for r_num, boss_data in bosses.items():
        rooms[f"room_{r_num}"]["enemy"] = boss_data
        rooms[f"room_{r_num}"]["items"].append("greater potion")
    rooms["room_1"]["items"] = ["iron sword", "healing herb"]
    return rooms

