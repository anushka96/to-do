import unittest
from rock_paper_scissors import RockPaperScissorsGame, CHOICES

class DummyRoot:
    def title(self, text):
        pass

class TestRockPaperScissorsGame(unittest.TestCase):
    def setUp(self):
        self.game = RockPaperScissorsGame(DummyRoot())

    def test_tie(self):
        for choice in CHOICES:
            self.assertEqual(self.game._determine_winner(choice, choice), 'tie')

    def test_player_wins(self):
        self.assertEqual(self.game._determine_winner('Rock', 'Scissors'), 'win')
        self.assertEqual(self.game._determine_winner('Paper', 'Rock'), 'win')
        self.assertEqual(self.game._determine_winner('Scissors', 'Paper'), 'win')

    def test_player_loses(self):
        self.assertEqual(self.game._determine_winner('Rock', 'Paper'), 'lose')
        self.assertEqual(self.game._determine_winner('Paper', 'Scissors'), 'lose')
        self.assertEqual(self.game._determine_winner('Scissors', 'Rock'), 'lose')

if __name__ == '__main__':
    unittest.main()
