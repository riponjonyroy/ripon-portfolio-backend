from django.test import TestCase
from rest_framework.test import APIClient
from .models import ContactMessage


class ContactAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/contact/'
        self.valid_payload = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Hello from the test suite',
            'message': 'This is a test message from the automated test suite.',
        }

    def test_valid_post_returns_201(self):
        response = self.client.post(self.url, self.valid_payload, format='json')
        self.assertEqual(response.status_code, 201)

    def test_valid_post_creates_db_record(self):
        self.client.post(self.url, self.valid_payload, format='json')
        self.assertEqual(ContactMessage.objects.count(), 1)
        msg = ContactMessage.objects.first()
        self.assertEqual(msg.name, 'Test User')
        self.assertFalse(msg.is_read)

    def test_missing_name_returns_400(self):
        payload = {**self.valid_payload}
        del payload['name']
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, 400)

    def test_missing_email_returns_400(self):
        payload = {**self.valid_payload}
        del payload['email']
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, 400)

    def test_missing_message_returns_400(self):
        payload = {**self.valid_payload}
        del payload['message']
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, 400)

    def test_invalid_email_returns_400(self):
        payload = {**self.valid_payload, 'email': 'not-an-email'}
        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, 400)
