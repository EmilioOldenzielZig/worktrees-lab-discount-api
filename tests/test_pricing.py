import unittest

from estimate.pricing import LineItem, subtotal_cents, total_cents, vat_cents


class PricingTest(unittest.TestCase):
    def test_subtotal_adds_line_totals(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(subtotal_cents(items), 89900)

    def test_vat_is_rounded_once_on_the_subtotal(self):
        items = [LineItem("Screw", 1, 3)] * 3
        self.assertEqual(vat_cents(subtotal_cents(items)), 2)

    def test_total_is_subtotal_plus_vat(self):
        items = [LineItem("Wall tiles", 12, 4250), LineItem("Sink and tap", 1, 38900)]
        self.assertEqual(total_cents(items), 89900 + 17081)


if __name__ == "__main__":
    unittest.main()
