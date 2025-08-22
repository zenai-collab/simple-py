import unittest
from unittest.mock import patch
import builtins
import game

class TestRockPaperScissors(unittest.TestCase):
    def test_tie(self):
        with patch('builtins.input', side_effect=['rock', 'no']), \
             patch('random.choice', return_value='rock'):
            with patch('builtins.print') as mock_print:
                game.play_game()
                self.assertIn(
                    unittest.mock.call("It's a tie!"),
                    mock_print.mock_calls
                )

    def test_user_win(self):
        with patch('builtins.input', side_effect=['rock', 'no']), \
             patch('random.choice', return_value='scissors'):
            with patch('builtins.print') as mock_print:
                game.play_game()
                self.assertIn(
                    unittest.mock.call('You win this round!'),
                    mock_print.mock_calls
                )

    def test_computer_win(self):
        with patch('builtins.input', side_effect=['rock', 'no']), \
             patch('random.choice', return_value='paper'):
            with patch('builtins.print') as mock_print:
                game.play_game()
                self.assertIn(
                    unittest.mock.call('Computer wins this round!'),
                    mock_print.mock_calls
                )

    def test_invalid_input(self):
        with patch('builtins.input', side_effect=['invalid', 'rock', 'no']), \
             patch('random.choice', return_value='rock'):
            with patch('builtins.print') as mock_print:
                game.play_game()
                self.assertIn(
                    unittest.mock.call('Invalid choice. Please try again.'),
                    mock_print.mock_calls
                )

if __name__ == '__main__':
    unittest.main()
