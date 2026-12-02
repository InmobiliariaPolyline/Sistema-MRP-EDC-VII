"""Reconocer cuando la base de datos no responde (proyecto de Supabase pausado o sin red) para dar un aviso útil."""
import unittest

from modules import ui


class ConnectError(Exception):
    pass


class UnreachableTests(unittest.TestCase):
    def test_dns_and_connection_failures_are_unreachable(self):
        self.assertTrue(ui.database_unreachable(ConnectError("[Errno 11001] getaddrinfo failed")))
        self.assertTrue(ui.database_unreachable(OSError("Temporary failure in name resolution")))
        self.assertTrue(ui.database_unreachable(TimeoutError("The read operation timed out")))

    def test_other_errors_are_not(self):
        self.assertFalse(ui.database_unreachable(ValueError("La orden ya recibió material")))
        self.assertFalse(ui.database_unreachable(KeyError("total")))


if __name__ == "__main__":
    unittest.main()
