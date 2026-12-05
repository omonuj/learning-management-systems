from django.test import TestCase
from notifications.models import Notification


class NotificationModelTests(TestCase):
    def test_new_notification_is_unseen(self):
        notification = Notification.objects.create(type="New Order")

        self.assertFalse(notification.seen)
        self.assertEqual(str(notification), "New Order")
