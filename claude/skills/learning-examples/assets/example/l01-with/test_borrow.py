import unittest

from borrow import borrow, make_pool


class Borrow(unittest.TestCase):
    def test_gives_it_back_after_the_block(self):
        pool = make_pool()
        *others, lent = pool
        with borrow(pool) as given:
            self.assertIs(given, lent)
            self.assertEqual(pool, others)
        self.assertEqual(pool, [*others, lent])
        self.assertIs(pool[-1], lent)

    def test_gives_it_back_when_the_block_fails(self):
        pool = make_pool()
        *others, lent = pool
        try:
            with borrow(pool):
                raise ValueError("the query failed")
        except ValueError:
            pass
        self.assertEqual(pool, [*others, lent])
        self.assertIs(pool[-1], lent)

    def test_lets_the_blocks_error_through(self):
        with self.assertRaises(ValueError):
            with borrow(make_pool()):
                raise ValueError("the query failed")
