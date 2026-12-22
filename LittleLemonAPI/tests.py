from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import MenuItem


class MenuItemPermissionTests(APITestCase):
    def setUp(self):
        self.item = MenuItem.objects.create(title="Pasta", price="10.00", inventory=5)
        self.payload = {"title": "Soup", "price": "5.00", "inventory": 3}

    def test_everyone_can_read(self):
        self.assertEqual(self.client.get("/api/menu-items/").json()[0]["title"], "Pasta")
        self.assertEqual(self.client.get(f"/api/menu-items/{self.item.pk}").status_code, 200)

    def test_visitors_cannot_add_or_delete(self):
        self.assertEqual(self.client.post("/api/menu-items/", self.payload).status_code, 403)
        self.assertEqual(self.client.delete(f"/api/menu-items/{self.item.pk}").status_code, 403)
        self.assertEqual(MenuItem.objects.count(), 1)

    def test_logged_in_users_can_add_and_delete(self):
        self.client.force_authenticate(User.objects.create_user(username="mona", password="ABC123789"))
        self.assertEqual(self.client.post("/api/menu-items/", self.payload).status_code, 201)
        self.assertEqual(self.client.delete(f"/api/menu-items/{self.item.pk}").status_code, 204)
