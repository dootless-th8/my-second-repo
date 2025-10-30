from character import Character
import random

def main():
    hero = Character("Knight", 30, 5)
    enemy1 = Character("Goblin 1", 20, 3)
    enemy2 = Character("Goblin 2", 20, 3)

    print(hero)
    print(enemy1)
    print(enemy2)

    while hero.is_alive() and (enemy1.is_alive() or enemy2.is_alive()):
        # Hero determining fates of his enemies
        flip_coin = random.randint(0,1)        
        if flip_coin == 0:
            # Ignore deadman
            if not enemy1.is_alive():
                hero.attack(enemy2)
            else: hero.attack(enemy1)
        elif flip_coin == 1:
            # Ignore deadman
            if not enemy2.is_alive():
                hero.attack(enemy1)
            else: hero.attack(enemy2)

        # States for enemies attack
        g1_flip_coin = random.randint(1,5)
        g2_flip_coin = random.randint(1,5)
        if enemy1.is_alive() and g1_flip_coin >= 2:
            if flip_coin:
                enemy1.attack(hero)
        if enemy2.is_alive() and g2_flip_coin >= 2:
            if flip_coin:
                enemy2.attack(hero)

        print(hero)
        print(enemy1)
        print(enemy2)
        print()

    print("Battle over!")
    if hero.is_alive():
        print(f"{hero.name} wins!")
    elif enemy1.is_alive() and enemy2.is_alive():
        print(f"Both enemies has slayed the {hero.name}!")
    elif enemy1.is_alive():
        print(f"{enemy1.name} has slayed the {hero.name}!")
    elif enemy1.is_alive():
        print(f"{enemy2.name} has slayed the {hero.name}!")
    else:
        print()
if __name__ == "__main__":
    main()

