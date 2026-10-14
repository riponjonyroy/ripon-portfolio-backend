from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Skill, Project, Experience, Certification
import datetime


class PortfolioAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

        # Create test data
        Skill.objects.create(name='AWS', category='cloud', icon_class='fab fa-aws', order=1)
        Skill.objects.create(name='Azure', category='cloud', icon_class='fab fa-microsoft', order=2)

        Project.objects.create(
            title='Test Project',
            slug='test-project',
            description='A test project',
            tech_stack='Django, React',
            featured=True,
            order=1,
        )

        Experience.objects.create(
            title='DevSecOps Engineer',
            company='World Vision International',
            location='Bangladesh',
            start_date=datetime.date(2022, 1, 1),
            description='Leading DevSecOps practices.',
            order=1,
        )

        Certification.objects.create(
            name='AWS Cloud Practitioner',
            issuer='Amazon Web Services',
            issued_date=datetime.date(2022, 6, 1),
        )

    def test_skills_list_returns_200(self):
        response = self.client.get('/api/skills/')
        self.assertEqual(response.status_code, 200)

    def test_skills_list_returns_json(self):
        response = self.client.get('/api/skills/')
        self.assertEqual(response['Content-Type'], 'application/json')

    def test_skills_list_contains_data(self):
        response = self.client.get('/api/skills/')
        data = response.json()
        # DRF pagination wraps in results
        results = data.get('results', data)
        self.assertGreaterEqual(len(results), 2)

    def test_projects_list_returns_200(self):
        response = self.client.get('/api/projects/')
        self.assertEqual(response.status_code, 200)

    def test_projects_list_contains_data(self):
        response = self.client.get('/api/projects/')
        data = response.json()
        results = data.get('results', data)
        self.assertGreaterEqual(len(results), 1)

    def test_experience_list_returns_200(self):
        response = self.client.get('/api/experience/')
        self.assertEqual(response.status_code, 200)

    def test_experience_list_contains_data(self):
        response = self.client.get('/api/experience/')
        data = response.json()
        results = data.get('results', data)
        self.assertGreaterEqual(len(results), 1)

    def test_certifications_list_returns_200(self):
        response = self.client.get('/api/certifications/')
        self.assertEqual(response.status_code, 200)

    def test_certifications_list_contains_data(self):
        response = self.client.get('/api/certifications/')
        data = response.json()
        results = data.get('results', data)
        self.assertGreaterEqual(len(results), 1)
