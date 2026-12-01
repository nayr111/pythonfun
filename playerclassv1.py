class Player:
    def __init__(self, name, health=100):
        # store name and health on self
        self.name = name
        self.health = health
        
    def take_damage(self, amount):
        # subtract amount from self.health
        self.health = max(0, self.health - amount)

    def heal(self, amount):
        # add amount to self.health
        self.health = self.health + amount

    def status(self):
        # return f"{self.name} has {self.health} HP"
        return f"{self.name} has {self.health} HP"

    def attack(self, target, damage):
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        target.take_damage(damage)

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
