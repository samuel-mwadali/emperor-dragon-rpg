# Merchant Every 25 Rooms
SHOP_STOCK = {
    "healing herb": 15,
    "greater potion": 25,
    "magic scroll": 40,
    "steel blade": 80,
    "chainmail": 90,
    "dragon slayer": 200,
    "dragon plate": 220
}
def open_shop(player):
    print("\n ====== DUNGEON MERCHANT ======= ")
    while True:
        print(f"Your Gold: {player['gold']}")
        for item, price in SHOP_STOCK.items():
            print(f" - {item}: {price} gold")
        choice = input("Type item to buy (or 'exit'): ").strip().lower()

        if choice == "exit":
            break
        elif choice in SHOP_STOCK:
            cost = SHOP_STOCK[choice]
            if player["gold"] >= cost:
                player["gold"] -= cost
                player["inventory"].append(choice)
                print(f"Purchased {choice}!")
            else:
                print("Not enough gold!")
        else:
            print("Item not sold here.")