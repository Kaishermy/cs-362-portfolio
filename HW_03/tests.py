from credit_card_validator import credit_card_validator
import unittest
import string
import random


class TestCase(unittest.TestCase):
    def test1(self):
        tests_to_generate = 1000000
        for _ in range(tests_to_generate):
            # List of edge case lengths
            edge_cases = [14, 15, 16, 17]
            # 50% chance of generating an edge case
            odds_len = random.randint(0, 1)
            if odds_len == 1:
                length = random.choice(edge_cases)
            else:
                length = random.randint(0, 30)
            # 4/5 chance of generating a valid prefix
            odds_prefix = random.randint(0, 4)

            # Generate credit card number
            card_num = self.gen_num(length, odds_prefix)

            # Set expected result
            expected = False
            if length == 16:
                if card_num.startswith('4'):
                    expected = True
                elif len(card_num) >= 2 and 51 <= int(card_num[:2]) <= 55:
                    expected = True
                elif len(card_num) >= 4 and 2221 <= int(card_num[:4]) <= 2720:
                    expected = True
            elif length == 15:
                if card_num.startswith(('34', '37')):
                    expected = True
            # If the rest of the card is valid, check the check digit
            if expected:
                expected = self.check_luhn(card_num)

            # Generate failure message if credit_card_validator doesn't match
            if credit_card_validator(card_num) != expected:
                print('Failure: {} should be {}'.format(card_num, expected))

    def check_luhn(self, num):
        total = 0
        reverse_digits = num[::-1]  # Reverse since working backwards

        # Loop through the reversed card number using the index and its value
        for i, curr_digit in enumerate(reverse_digits):
            n = int(curr_digit)
            # Double every second digit
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n

        return total % 10 == 0

    def gen_num(self, length, odds_prefix):
        digits = string.digits
        # Ranges of valid prefixes
        prefixes = [(4, 4), (51, 55), (2221, 2720), (34, 34), (37, 37)]

        num = ''
        if odds_prefix > 0:  # If the card has a valid prefix, randomly add one
            prefix_range = random.choice(prefixes)
            prefix = str(random.randint(prefix_range[0], prefix_range[1]))
            num += prefix
        num += ''.join(random.choice(digits) for _ in range(length - len(num)))

        return num


if __name__ == '__main__':
    unittest.main()
