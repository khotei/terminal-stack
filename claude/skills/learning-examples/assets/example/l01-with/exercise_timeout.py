"""Your turn: give a connection another timeout for one block, and put the old one back.

Write `timeout` from memory, then run the last command of the lesson's header.

The check cannot tell a class from a generator: write it with one `yield`."""
import unittest
from contextlib import contextmanager


def timeout(connection, seconds):
    raise NotImplementedError("yours to write")


class Timeout(unittest.TestCase):
    def test_puts_the_old_timeout_back_even_after_a_failure(self):
        class Unforeseen(BaseException): pass

        for old in (5, 40):
            connection = {"timeout": old}
            with timeout(connection, old + 1):
                self.assertEqual(connection["timeout"], old + 1)
            self.assertEqual(connection["timeout"], old)
            for error in (ValueError, Unforeseen):
                with self.assertRaises(error):
                    with timeout(connection, 30):
                        self.assertEqual(connection["timeout"], 30)
                        raise error("the query failed")
                self.assertEqual(connection["timeout"], old)
