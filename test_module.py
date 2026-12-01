import unittest
import mean_var_std


class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual = mean_var_std.calculate([26, 6, 5, 8, 4, 1, 0, 1, 9])
        expected = {
            'mean': [
                [11.333333333333334, 3.6666666666666665, 5.0],
                [12.333333333333334, 4.333333333333333, 3.3333333333333335],
                6.666666666666667,
            ],
            'variance': [
                [132.88888888888889, 3.5555555555555554, 10.666666666666666],
                [90.88888888888889, 8.222222222222221, 16.22222222222222],
                58.666666666666664,
            ],
            'standard deviation': [
                [11.52774431269573, 1.8856180831641267, 3.265986323710904],
                [9.53356643071674, 2.8674417556808756, 4.027681991148755],
                7.659416005479954,
            ],
            'max': [[26, 6, 9], [26, 8, 9], 26],
            'min': [[0, 1, 1], [5, 1, 0], 0],
            'sum': [[34, 11, 15], [37, 13, 10], 60],
        }
        self.assertEqual(actual, expected, "Expected different output when calling 'calculate()' with '[26,6,5,8,4,1,0,1,9]'")

    def test_calculate_value_error(self):
        self.assertRaises(ValueError, mean_var_std.calculate, [2, 6, 2, 8, 4, 3, 1])


if __name__ == "__main__":
    unittest.main()