from decimal import Decimal

from django.template.loader import render_to_string
from django.test import SimpleTestCase

from .models import Service


class ServicePriceDisplayTests(SimpleTestCase):
    def test_booking_displays_usd_in_dollars_without_changing_cents(self):
        service = Service(id=1, name="Coaching", currency="USD", amount=5000, active=True)

        html = render_to_string("Booking.html", {"services": [service]})

        self.assertIn("USD 50.00", html)
        self.assertNotIn("USD 5000.00", html)
        self.assertEqual(service.amount, 5000)
        self.assertEqual(service.display_amount, Decimal("50.00"))

    def test_zero_decimal_currency_is_not_divided(self):
        service = Service(name="Coaching", currency="jpy", amount=5000)

        self.assertEqual(service.display_amount, Decimal("5000"))

    def test_special_two_decimal_currency_is_divided(self):
        service = Service(name="Coaching", currency="UGX", amount=5000)

        self.assertEqual(service.display_amount, Decimal("50"))
