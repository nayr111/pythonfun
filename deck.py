import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __repr__(self):
        return f"Card('{self.suit}', '{self.rank}')"

class Deck:
    SUITS = ['Spades', 'Hearts', 'Diamonds', 'Clubs']
    RANKS = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
    def __init__(self):
        self.cards = []
        for suit in self.SUITS:
            for rank in self.RANKS:
                new_card = Card(suit, rank)
                self.cards.append(new_card)

    def shuffle(self):
        if len(self.cards) > 1:
            random.shuffle(self.cards)

    def draw(self):
        if self.cards:
            return self.cards.pop()
        else:
            raise ValueError("The deck is empty!")

    def __len__(self):
        return len(self.cards)

# test cases
# - shuffle
deck = Deck()
deck.shuffle()

for card in deck.cards[:5]:
    print(card)

# - draw
print()
drawn_deck = deck.draw()
print(f"You pulled {card}")
print(len(deck))






        
