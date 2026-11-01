from django.test import TestCase
from django.urls import reverse


class DashboardPageTests(TestCase):
    def test_dashboard_returns_success(self):
        response = self.client.get(reverse("dashboard:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Tableau de bord")
        self.assertContains(response, "Données de démonstration")
