from django.test import TestCase
from courses.models import Category, Courses


class CourseModelTests(TestCase):
    def test_category_generates_slug_from_title(self):
        category = Category(title="Data Science", slug="")

        category.save()

        self.assertEqual(category.slug, "data-science")

    def test_course_generates_slug_from_title(self):
        course = Courses(title="Django for Beginners", slug="", course_id="000001")

        course.save()

        self.assertEqual(course.slug, "django-for-beginners")
