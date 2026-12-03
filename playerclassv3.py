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

class Boss(Player):
    def __init__(self, name, health=250, title="Demon King"):
        super().__init__(name, health)
        self.title = title
        self.is_enraged = False

    def status(self):
        return f"{self.title} {self.name} has {self.health} HP!"

    def gloom_blast(self, target):
        if self.health <= 100 and not self.is_enraged:
            print(f"{self.name} enters Phase 2: Enraged!")
            self.is_enraged = True
        if self.is_enraged:
            damage = 60
        else:
            damage = 35
        print(f"{self.title} {self.name} unleashes Gloom Blast for {damage} damage!")
        target.take_damage(damage)

hero = Player("Link")
boss = Boss("Ganondorf", 250, "Demon King")

print(boss.status())          # Demon King Ganondorf has 250 HP!
boss.gloom_blast(hero)        # Phase 1: 35 damage -> Link drops to 65 HP

hero.equip(master_sword)
hero.attack(boss)             # 50 damage -> Ganondorf: 200 HP
hero.attack(boss)             # 50 damage -> Ganondorf: 150 HP
hero.attack(boss)             # 50 damage -> Ganondorf: 100 HP

boss.gloom_blast(hero)        # Triggers Phase 2! Deals 60 damage -> Link drops to 5 HP!
print(hero.status())          # Link has 5 HP
