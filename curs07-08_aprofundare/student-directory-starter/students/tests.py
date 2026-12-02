from django.test import TestCase


class StudentsApiTests(TestCase):
    def test_list_returns_json(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("items", response.json())

    # TODO 6 (E3): adăugați un test pentru /api/health/ care verifică
    # atât codul HTTP 200, cât și conținutul JSON cerut în enunț.

    def test_health_check_ok(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
