import random

class Weapon:
    def __init__(self, name, damage, durability=100):
        # store name, damage, and durability on self
        self.name = name
        self.damage = damage
        self.durability = durability

    def use(self):
        # reduce durability by 10 (not below 0) and warn if it hits 0
        self.durability = max(0, self.durability -10)
        if self.durability == 0:
            print(f"{self.name} broke!")

    def __str__(self):
        # return f"{self.name} (DMG: {self.damage}, Durability: {self.durability})"
        return f"{self.name} (DMG: {self.damage}, Durability: {self.durability})"

    def __add__(self, other):
        fused_name = f"{self.name}-{other.name}"
        fused_damage = self.damage + other.damage
        fused_durability = self.durability + other.durability
        return Weapon(fused_name, fused_damage, fused_durability)

class Player:
    def __init__(self, name, health=100, rupees=0, inventory=None, equipped_weapon=None, is_dodging=False, max_health=100):
        # store name, health, rupees, and inventory on self
        self.name = name
        self._health = health
        self._rupees = rupees
        self.inventory = inventory if inventory is not None else []
        self.equipped_weapon = equipped_weapon
        self.is_dodging = is_dodging
        self.max_health = max_health

    def take_damage(self, amount):
        if self.is_dodging:
            self.is_dodging = False # reset dodge stance after the enemy swings
            if random.random() < 0.60: # 60% chance to succeed!
                print(f"PERFECT DODGE! {self.name} avoids all {amount} damage!")
                return # exit early so Link takes 0 damage!
            else:
                print(f"{self.name} tried to dodge, but was too slow!")
        self._health = max(0, self._health - amount)

    def heal(self, amount):
        # add amount to self.health
        self._health = min(self.max_health, self._health + amount)

    def __str__(self):
        # return f"{self.name} has {self._health} HP"
        return f"{self.name} has {self._health} HP"

    def add_rupees(self, amount):
        # add amount to self._rupees
        self._rupees = self._rupees + amount

    def pick_up(self, item):
        # add item to self.inventory
        self.inventory.append(item)

    def use_potion(self):
        if "Red Potion" in self.inventory:
            self.heal(50)
            self.inventory.remove("Red Potion")
            print(f"{self.name} drank a Red Potion and healed 50 HP!")
        else:
            print("No Red Potion in inventory!")

    def equip(self, weapon):
        self.equipped_weapon = weapon
        print(f"{self.name} equipped {weapon.name}!")

    def attack(self, target, base_damage=10):
        if self.equipped_weapon and self.equipped_weapon.durability > 0:
            base_damage += self.equipped_weapon.damage
            self.equipped_weapon.use()
        
        print(f"{self.name} attacks {target.name} for {base_damage} damage!")
        target.take_damage(base_damage)

    def dodge(self):
        self.is_dodging = True
        print(f"{self.name} prepares to dodge the next attack!")

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, value):
        self._health = max(0, min(self.max_health, value))

    @property
    def rupees(self):
        return self._rupees

    @rupees.setter
    def rupees(self, value):
        if value < 0:
            print("Not enough Rupees!")
        else:
            self._rupees = value

class Boss(Player):
    def __init__(self, name, health=250, title="Demon King"):
        super().__init__(name, health)
        self.title = title
        self.is_enraged = False

    def __str__(self):
        return f"{self.title} {self.name} has {self._health} HP!"

    def gloom_blast(self, target):
        if self._health <= 100 and not self.is_enraged:
            print(f"{self.name} enters Phase 2: Enraged!")
            self.is_enraged = True
        if self.is_enraged:
            damage = 60
        else:
            damage = 35
        print(f"{self.title} {self.name} unleashes Gloom Blast for {damage} damage!")
        target.take_damage(damage)

    def attack(self, target):
        self.gloom_blast(target)

class Bokoblin(Player):
    def __init__(self, name, health=40):
        super().__init__(name, health)

    def attack(self, target):
        print("Bokoblin swings a wooden stick for 8 damage!")
        target.take_damage(8)

class Lynel(Player):
    def __init__(self, name, health=180):
        super().__init__(name, health)

    def attack(self, target):
        print("Lynel charges with a Savage Crusher for 30 damage!")
        target.take_damage(30)

class Shop:
    def __init__(self, keeper="Beedle"):
        self.keeper = keeper
        self.stock = {
            "1": {"item": "Red Potion", "price": 20, "type": "potion"},
            "2": {"item": Weapon("Royal Broadsword", 28, durability=60), "price": 50, "type": "weapon"},
            "3": {"item": Weapon("Savage Lynel Sword", 45, durability=40), "price": 90, "type": "weapon"}
        }

    def open_shop(self, player):
        print(f"\n=== {self.keeper.upper()}'S TRAVELING SHOP ===")
        print(f"Welcome, {player.name}! You have {player.rupees} Rupees.")

        while True:
            print("\nItems for sale:")
            for key, info in self.stock.items():
                print(f"  ({key}) {info['item']} - {info['price']} Rupees")
            print("  (4) Leave Shop")

            choice = input("What would you like to buy? ")

            if choice == "4":
                print(f"{self.keeper}: Thank you! Safe travels!")
                break
            elif choice in self.stock:
                selected = self.stock[choice]
                price = selected["price"]

                if player.rupees >= price:
                    player.rupees -= price # uses encapsulated setter @rupees.setter!
                    if selected["type"] == "potion":
                        player.pick_up(selected["item"])
                        print(f"Bought Red Potion! Rupees left: {player.rupees}")
                    elif selected["type"] == "weapon":
                        player.equip(selected["item"])
                        print(f"Bought and equipped {selected['item'].name}! Rupees left: {player.rupees}")
                else:
                    print(f"{self.keeper}: Sorry, you need {price} Rupees for that!")
            else:
                print(f"{self.keeper}: Huh? Pick a valid number!")

# example weapons:
master_sword = Weapon("Master Sword", 40, durability=999)
boko_club = Weapon("Boko Club", 12, durability=20)
lynel_horn = Weapon("Silver Lynel Horn", 35, durability=50)
fused_club = boko_club + lynel_horn

hero = Player("Link", rupees=30)
shop = Shop()
hero.equip(fused_club)
hero.pick_up("Red Potion")

guantlet = [
    Bokoblin("Red Bokoblin"),
    Lynel("Silver Lynel"),
    Boss("Ganondorf", 250, "Demon King")
]

print("\n=== HYRULE CASTLE GUANTLET ===")

for stage, enemy in enumerate(guantlet, start=1):
    # stop the guantlet immediately if Link died in an earlier stage
    if hero.health <= 0:
        break

    print(f"\n--- STAGE {stage}: {enemy.name.upper()} APPEARS! ---")

    while hero.health > 0 and enemy.health > 0:
        print(f"\n{hero} | {enemy}")
        choice = input("Choose action: (1) Attack (2) Use Red Potion (3) Dodge: ")

        if choice == "1":
            hero.attack(enemy)
        elif choice == "2":
            hero.use_potion()
        elif choice == "3":
            hero.dodge()
        else:
            print("Invalid choice! Link hesitates...")

        # check if the enemy is still standing before their turn!
        if enemy.health > 0:
            hp_before = hero.health
            enemy.attack(hero)

            # if Link chose Dodge AND took 0 damage, trigger FLURRY RUSH!
            if choice == "3" and hero.health == hp_before:
                print(f"FLURRY RUSH! {hero.name} counters immediately!")
                hero.attack(enemy)
    
    # reward link if he survived the stage!
    if hero.health > 0:
        print(f"\n{enemy.name} defeated!")
        if stage == 1:
            hero.rupees += 30
            print("Loot dropped: 30 Rupees!")
            shop.open_shop(hero)
        elif stage == 2:
            hero.rupees += 60
            hero.heal(50)
            print("The Silver Lynel dropped 60 Rupees and healed Link for 50 HP!")
            shop.open_shop(hero)

# final outcome
if hero.health > 0:
    print(f"\nCONGRATULATIONS! {hero.name} conquered the Hyrule Gauntlet and saved Hyrule!" )
else:
    print(f"\nGAME OVER! {hero.name} fell in battle...")





