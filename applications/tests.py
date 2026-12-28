from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Application


class ApplicationTests(TestCase):
    def setUp(self):
        self.anna = User.objects.create_user(username="anna", password="test-pass-123")
        self.ben = User.objects.create_user(username="ben", password="test-pass-123")
        self.application = Application.objects.create(owner=self.anna, company="SAP")

    def test_login_is_required(self):
        response = self.client.get(reverse("application_list"))

        self.assertEqual(response.status_code, 302)

    def test_user_sees_own_application(self):
        self.client.force_login(self.anna)
        response = self.client.get(reverse("application_list"))

        self.assertContains(response, "SAP")

    def test_other_user_cannot_delete(self):
        self.client.force_login(self.ben)
        response = self.client.post(reverse("application_delete", args=[self.application.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertEqual(Application.objects.count(), 1)