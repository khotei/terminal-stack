"""Your turn: give a connection another timeout for one block, and put the old one back.

Write `timeout` from memory, then run the last command of the lesson's header."""
import unittest
from contextlib import contextmanager


def timeout(connection, seconds):
    raise NotImplementedError("yours to write")


class Timeout(unittest.TestCase):
    def test_puts_the_old_timeout_back_even_after_a_failure(self):
        connection = {"timeout": 5}
        with self.assertRaises(ValueError):
            with timeout(connection, 30):
                self.assertEqual(connection["timeout"], 30)
                raise ValueError("the query failed")
        self.assertEqual(connection["timeout"], 5)
