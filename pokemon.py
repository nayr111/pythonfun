class Pokemon:
    def __init__(self, name, health=100):
        self.name = name
        self.health = health

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def heal(self, amount):
        self.health = self.health + amount

    def status(self):
        return f"{self.name} has {self.health} HP"

    def attack(self, target, damage):
        print(f"{self.name} attacks {target.name} for {damage} damage!")

pokemon = Pokemon("Pikachu")
boss = Pokemon("Mewtwo", 250)

print("--BATTLE!--")
print(pokemon.status())
print(boss.status())

print("Mewtwo uses Psychic Ball!")
pokemon.take_damage(10)
print(pokemon.status())

print("Pikachu uses Potion!")
pokemon.heal(10)
print(pokemon.status())

print("Pikachu uses thunderbolt!")
boss.take_damage(250)
print(boss.status())
print("Pikachu is victorious!")