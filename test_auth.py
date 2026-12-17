import unittest
from auth import hash_password, verify_password

class AuthTests(unittest.TestCase):
    def test_password(self):
        hashed = hash_password("example-password")
        self.assertTrue(verify_password("example-password", hashed))
        self.assertFalse(verify_password("wrong", hashed))
    def test_salt(self):
        self.assertNotEqual(hash_password("same"), hash_password("same"))
    def test_legacy_rejected(self):
        self.assertFalse(verify_password("old", "old"))
