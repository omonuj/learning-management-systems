from django.contrib.auth import get_user_model
from django.test import TestCase
from teachers.models import Coupon, Teacher


class TeacherModelTests(TestCase):
    def test_teacher_string_uses_full_name(self):
        user = get_user_model().objects.create_user(
            full_name="Alex Tutor",
            username="alex-tutor",
            email="alex@example.com",
            password="pw123456",
        )
        teacher = Teacher.objects.create(user=user, full_name="Alex Tutor", bio="", about="")

        self.assertEqual(str(teacher), "Alex Tutor")

    def test_coupon_string_uses_code(self):
        coupon = Coupon.objects.create(code="SAVE15", discount="15.00")

        self.assertEqual(str(coupon), "SAVE15")
