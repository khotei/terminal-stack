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
        class Unforeseen(BaseException): pass

        pool = make_pool()
        *others, lent = pool
        try:
            with borrow(pool):
                raise Unforeseen("the query failed")
        except Unforeseen:
            pass
        self.assertEqual(pool, [*others, lent])
        self.assertIs(pool[-1], lent)

    def test_lets_the_blocks_error_through(self):
        error = ValueError("the query failed")
        with self.assertRaises(ValueError) as caught:
            with borrow(make_pool()):
                raise error
        self.assertIs(caught.exception, error)
