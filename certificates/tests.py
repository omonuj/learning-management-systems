from django.test import TestCase
from certificates.models import Certificate
from courses.models import Courses


class CertificateModelTests(TestCase):
    def test_certificate_string_uses_course_title(self):
        course = Courses.objects.create(title="Learning Django", course_id="000003")
        certificate = Certificate.objects.create(courses=course, certificate_id="654321")

        self.assertEqual(str(certificate), "Learning Django")
