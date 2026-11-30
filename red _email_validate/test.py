import unittest
from email_validator import is_valid_email


class TestEmailValidator(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(is_valid_email("aya@gmail.com"))

    def test_email_without_at(self):
        self.assertFalse(is_valid_email("ayagmail.com"))

    def test_email_without_domain(self):
        self.assertFalse(is_valid_email("aya@"))

    def test_email_without_username(self):
        self.assertFalse(is_valid_email("@gmail.com"))

    def test_email_with_two_at(self):
        self.assertFalse(is_valid_email("aya@@gmail.com"))

    def test_email_without_dot(self):
        self.assertFalse(is_valid_email("aya@gmail"))

    def test_email_with_spaces(self):
        self.assertFalse(is_valid_email("aya @gmail.com"))


if __name__ == "main":
    unittest.main()