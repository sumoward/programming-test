"""
Unit test for card game

"""

import unittest
from card_game import Card_Game


class CardGameTestCase(unittest.TestCase):

    def setUp(self):
        self.game = Card_Game()

    def test_deal(self):
        full_deck = set(self.game.pack)
        player1, player2 = self.game.deal()
        self.assertEqual(5, len(player1))
        self.assertEqual(5, len(player2))
        self.assertEqual(5, len(set(player1)))
        self.assertEqual(5, len(set(player2)))
        self.assertEqual(0, len(set(player1) & set(player2)))
        self.assertEqual(full_deck - set(player1 + player2), set(self.game.pack))
        self.assertEqual(42, len(self.game.pack))
        self.assertEqual((player1, player2), self.game.deal())
        self.assertEqual(42, len(self.game.pack))

    def test_empty_deck(self):
        self.assertEqual(52, len({self.game.deal_card() for _ in range(52)}))
        with self.assertRaises(IndexError):
            self.game.deal_card()
        with self.assertRaises(ValueError):
            self.game.deal()
        self.assertEqual(([], []), (self.game.player1, self.game.player2))


if __name__ == "__main__":
    unittest.main()
