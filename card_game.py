"""Shuffle a standard deck and deal two five-card hands."""
import random


class Card_Game:
    def __init__(self):
        self.pack = [rank + suit for suit in 'cdhs' for rank in 'A23456789TJQK']
        random.shuffle(self.pack)
        self.player1 = []
        self.player2 = []

    def deal_card(self):
        """Remove and return the next card, or raise IndexError if empty."""
        return self.pack.pop()

    def deal(self):
        """Deal both hands once and return them on subsequent calls."""
        if not self.player1:
            if len(self.pack) < 10:
                raise ValueError('not enough cards for two five-card hands')
            for _ in range(5):
                self.player1.append(self.deal_card())
                self.player2.append(self.deal_card())
        return self.player1, self.player2


if __name__ == "__main__":
    game = Card_Game()
    player1, player2 = game.deal()
    print('Player 1:', ' '.join(player1))
    print('Player 2:', ' '.join(player2))