from django.test import TestCase
from django.urls import reverse

from .models import Enquiry

PAGES = ["home", "options", "calculator", "consultation", "contact"]


class PublicLayoutTests(TestCase):
    def test_pages_share_layout(self):
        for name in PAGES:
            with self.subTest(page=name):
                response = self.client.get(reverse(f"public:{name}"))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "base.html")
                for target in PAGES:
                    self.assertContains(response, f'href="{reverse(f"public:{target}")}"')

    def test_calculator(self):
        response = self.client.get(reverse("public:calculator"), {"income": 40000, "debts": 0, "deposit": 20000})
        self.assertContains(response, "£180000")
        self.assertContains(response, "£200000")

    def test_forms_save(self):
        data = {"name": "A", "email": "a@example.com", "message": "Hi"}
        for name in ["contact", "consultation"]:
            self.assertEqual(self.client.post(reverse(f"public:{name}"), data).status_code, 302)
        self.assertEqual(Enquiry.objects.count(), 2)
