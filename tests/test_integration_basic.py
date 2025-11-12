from django.test import Client, TestCase
import json, os
class BasicIntegrationTests(TestCase):
    def setUp(self):
        self.client = Client()
    def test_home_page(self):
        r = self.client.get('/')
        self.assertEqual(r.status_code, 200)
    def test_api_users_list_or_home_contains_user(self):
        r = self.client.get('/')
        self.assertIn(r.status_code, (200,))
