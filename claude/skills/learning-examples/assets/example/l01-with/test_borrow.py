import unittest

from borrow import borrow, make_pool


class Borrow(unittest.TestCase):
    def test_gives_it_back_after_the_block(self):
        pool = make_pool()
        lent = pool[0]
        with borrow(pool):
            self.assertEqual(len(pool), 0)
        self.assertTrue(any(c is lent for c in pool))

    def test_gives_it_back_when_the_block_fails(self):
        pool = make_pool()
        try:
            with borrow(pool):
                raise ValueError("the query failed")
        except ValueError:
            pass
        self.assertEqual(len(pool), 1)

    def test_lets_the_blocks_error_through(self):
        with self.assertRaises(ValueError):
            with borrow(make_pool()):
                raise ValueError("the query failed")
