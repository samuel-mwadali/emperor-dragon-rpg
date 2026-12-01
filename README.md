# 200 - Room Mega Dungeon RPG
A text-based dungeon crawler witten in Python using only built-in modules ('randim' and 'json').<br>Explore 200 procedurally generated rooms across 4 themed zones, loot secret vaults, trade with merchants, level up, and defeat the Emporor Dragon in Room 200
## project stucture
```text
mega_dungeon_200/
|-- main.py        # Main game loop, movement, XP leveling, and command parser
|-- map_data.py    # Generates 200 rooms across 4 zones + 40 secret vaults
|-- combat.py      # Turn-based combat, weapons, armor defense, magic scrolls
|-- shop.py        # Travelling merchant system every 25 rooms
|-- save_sytem.py  # JSON save & load game state
|-- README.md      # Game guide and setup instructions
```
## How to run
1. Make sure you have **Python 3** installed
2. clone or download this repository and open the folder in your terminal:
```bash
cd mega_dungeon_200
python main.py
```
## How to play
### Exploration & Gear Commands
| Command | Action | Example |
| :--- | :--- | :---- |
| 'go [direction]' | Move 'north' , 'south', 'east', or 'west' | 'go north' |
| 'get [item]' | Pick up an item or gold pouch in the room | 'get iron sword' |
| 'equip [item]' | Equip a weapon or armor from your bag | 'equip iron sword' |
| 'use [item]' | Use a 'healing herb' (+25 HP) or 'greater potion' (+60 HP) | 'use healing herb' |
| 'shop' | Trade with a merchant (found every 25 rooms) | 'shop' |
| 'stats' | View your level, XP, HP, Gold, and Bag | 'stats' |
| 'save' / 'load' | Save or load your progress ('dungeon200_save.json') | 'save' |
| 'quit' | Exit the game | 'quit' |

### Combat Commands
When you encounter an enemy, battle begins automatically:
* **'attack'** *(or press 'Enter')* - Strike with your equipped weapon.
* **'heal'** - Use a 'greater potion' or 'healing herb' from your bag.
* **'scroll'** - Cast a Fireball using a 'magic scroll'.
* **'run'** - 50% chance to escape back to the previous room.

### Strategy Tips
* **Secret Vaults:** Check 'east' on every 5th room ('5, 10, 15, ... ') for hidden treasure rooms.
* **Boss Keys:** Boss rooms ('50, 100, 150, 200) are locked. Collect the key 5 rooms earlier ('45', '95', '145', '195') to unlock them.