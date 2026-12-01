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

# example weapons:
master_sword = Weapon("Master Sword", 40, durability=999)
boko_club = Weapon("Boko Club", 12, durability=20)

class Player:
    def __init__(self, name, health=100, rupees=0, inventory=None, equipped_weapon=None):
        # store name, health, rupees, and inventory on self
        self.name = name
        self.health = health
        self.rupees = rupees
        self.inventory = inventory if inventory is not None else []
        self.equipped_weapon = equipped_weapon

    def take_damage(self, amount):
        # subtract amount from self.health
        self.health = max(0, self.health - amount)

    def heal(self, amount):
        # add amount to self.health
        self.health = self.health + amount

    def status(self):
        # return f"{self.name} has {self.health} HP"
        return f"{self.name} has {self.health} HP"

    def add_rupees(self, amount):
        # add amount to self.rupees
        self.rupees = self.rupees + amount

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

hero = Player("Link")
boss = Player("Ganondorf", 250)

print(hero.status()) # link has 100 HP
print(boss.status()) # ganondorf has 250 HP

hero.take_damage(35)
print(hero.status()) # link has 65 HP

hero.heal(20)
print(hero.status()) # link has 85 HP

# test the max() floor so health stops at 0 instead of going to negative
hero.take_damage(500)
print(hero.status()) # link has 0 HP
print(boss.status()) # ganondorf has 250 HP (completely unaffected!)

hero.attack(boss, 40)
print(boss.status()) # ganondorf has 210 HP

# test the weapons
hero.equip(boko_club)
hero.attack(boss) # 10 + 12 = 22 damage! Boko Club durability -> 10
hero.attack(boss) # 10 + 12 = 22 damage! Boko Club durability -> 0 ("Boko Club broke!")
hero.attack(boss) # Boko Club is broken, so back to 10 base damage!
print(boss.status()) # ganondorf has 156 HP

hero.equip(master_sword)
hero.attack(boss) # 10 + 40 = 50 damage!
print(boss.status()) # ganondorf has 136 HP
