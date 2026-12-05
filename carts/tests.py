from django.test import TestCase
from carts.models import Cart
from courses.models import Courses


class CartModelTests(TestCase):
    def test_cart_string_uses_course_title(self):
        course = Courses.objects.create(title="Learning Django", course_id="000002")
        cart = Cart.objects.create(courses=course, cart_id="123456")

        self.assertEqual(str(cart), "Learning Django")
