import unittest
from predict import MODEL, score

class Checks(unittest.TestCase):
    def test_examples(self):
        for data, expected in [((16, 69, 61), 63.26), ((16, 79, 61), 65.25), ((20, 80, 75), 67.26)]:
            self.assertEqual(round(score(data), 2), expected)

    def test_validation(self):
        for inputs in [(1, 50, 75), (12, 75, 101), (99, 75, 75), ()]:
            with self.assertRaises(ValueError):
                score(inputs)

    def test_metrics(self):
        self.assertEqual((MODEL['train'], MODEL['test']), (5284, 1322))
        self.assertEqual(round(MODEL['regression']['mae'], 2), 1.33)
        self.assertEqual(round(MODEL['baseline']['mae'], 2), 2.76)
