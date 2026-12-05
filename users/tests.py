from django.contrib.auth import get_user_model
from django.test import TestCase
from users.serializers import RegisterSerializer


class UserModelTests(TestCase):
    def test_create_user_hashes_password_and_sets_defaults(self):
        User = get_user_model()
        user = User.objects.create_user(
            full_name="Test User",
            username="tester",
            email="tester@example.com",
            password="s3cret-pass",
        )

        self.assertEqual(user.email, "tester@example.com")
        self.assertTrue(user.check_password("s3cret-pass"))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertEqual(user.role, User.LEARNER)

    def test_create_user_requires_an_email(self):
        User = get_user_model()

        with self.assertRaisesMessage(ValueError, "Users must have an email address"):
            User.objects.create_user(
                full_name="Test User",
                username="tester",
                email="",
                password="pw123456",
            )

    def test_create_superuser_sets_admin_flags(self):
        User = get_user_model()
        user = User.objects.create_superuser(
            full_name="Site Admin",
            username="admin",
            email="admin@example.com",
            password="pw123456",
        )

        self.assertTrue(user.is_admin)
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_active)
        self.assertTrue(user.is_superadmin)

    def test_string_representation_is_email(self):
        User = get_user_model()
        user = User.objects.create_user(
            full_name="Test User",
            username="tester2",
            email="tester2@example.com",
            password="pw123456",
        )

        self.assertEqual(str(user), "tester2@example.com")

    def test_registration_serializer_creates_user_with_hashed_password(self):
        serializer = RegisterSerializer(data={
            "full_name": "Test User",
            "username": "serializer-user",
            "email": "serializer@example.com",
            "password": "pw123456",
        })

        self.assertTrue(serializer.is_valid(), serializer.errors)
        user = serializer.save()

        self.assertEqual(user.email, "serializer@example.com")
        self.assertTrue(user.check_password("pw123456"))
