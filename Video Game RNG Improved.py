import random
character = {
    "Name": "Ronnie the Wizard",
    "Class": "Wizard",
    "Level": 20,
    "Health": 80,
    "Weapon": "Death Staff",
    "Attack": 13
    #Building the main character 
}

enemy = {
    "Name": "Troll",
    "Health": 30,
    "Attack": 10
    #Using variables creating the enemy that the character will have to face
}

def attack(attacker, target):
    damage = attacker["Attack"]
    target["Health"] -= damage
    print(attacker["Name"], "uses Small Attack on", target["Name"])
    print("Damage dealt:", damage)
    print(target["Name"], "health:", target["Health"])
#Building the attack system for the code. 
print(character)
while character["Health"] > 0 and enemy["Health"] > 0:
    choice = input("1) Attack  2) Heal  3) Run: ")

    if choice == "1":
        damage = random.randint(5, character["Attack"])
        enemy["Health"] -= damage
        print("Ronnie hits the Troll for", damage)
    elif choice == "2":
        character["Health"] += 15
        print("Ronnie heals! Health:", character["Health"])
    elif choice == "3":
        print("Ronnie ran away!")
        break

    if enemy["Health"] > 0:
        attack(enemy, character)

if character["Health"] <= 0:
    print("Game Over!")
elif enemy["Health"] <= 0:
    print("The Troll is defeated!")
