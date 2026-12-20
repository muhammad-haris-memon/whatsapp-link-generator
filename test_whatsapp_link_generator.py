import unittest
from whatsapp_link_generator import normalize_number, build_link


class TestWhatsAppLinkGenerator(unittest.TestCase):
    def test_plain_number(self):
        self.assertEqual(build_link("1234567890"), "https://wa.me/1234567890")

    def test_formatted_number(self):
        self.assertEqual(normalize_number("+1 (234) 567-890"), "1234567890")

    def test_double_zero_prefix(self):
        self.assertEqual(normalize_number("001234567890"), "1234567890")

    def test_message_is_url_encoded(self):
        link = build_link("1234567890", "Hello, I want to order!")
        self.assertEqual(link, "https://wa.me/1234567890?text=Hello%2C%20I%20want%20to%20order%21")

    def test_invalid_numbers(self):
        for bad in ["123", "abcdefghij", "0123456789", "1234567890123456", ""]:
            with self.assertRaises(ValueError):
                normalize_number(bad)


if __name__ == "__main__":
    unittest.main()
