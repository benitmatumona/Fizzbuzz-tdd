import unittest

def fizzbuzz(n: int)-> str:
    return 'FizzBuzz' if n% 3 == 0 and n% 5 == 0 else 'Fizz' if n% 3 == 0 else 'Buzz' if n% 5 == 0 else str(n)

class TestFizzBuzz(unittest.TestCase):
    def setUp(self):
        self.number = 0
    def test_thatInputExist(self):
        self.assertIsNotNone(self.number)
    def test_thatInputIsInteger(self):
        self.assertIsInstance(self.number, int)
    def test_fizzbuzzExist(self):
        self.assertIsNotNone(fizzbuzz(self.number))
    def test_fizzbuzzZero(self):
        self.assertIsInstance(fizzbuzz(self.number), str)
    def test_fizzBuzzOfZero(self):
        self.assertEqual(fizzbuzz(3), 'Fizz')
    def test_fizzbuzzFive(self):
        self.assertEqual(fizzbuzz(5), 'Buzz')
    def test_fizzBuzzFifteen(self):
        self.assertEqual(fizzbuzz(15), 'FizzBuzz')
    def test_fizzbuzzSeven(self):
        self.assertEqual(fizzbuzz(7), '7')
    def test_fizzbuzzZero(self):
        self.assertEqual(fizzbuzz(0), 'FizzBuzz')

if __name__ == '__main__':
    unittest.main()