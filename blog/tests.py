from django.test import TestCase
from rest_framework.test import APIClient
from .models import Category, Tag, Post
import datetime


class BlogAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

        category = Category.objects.create(name='DevOps', slug='devops')
        tag = Tag.objects.create(name='AWS', slug='aws')

        # Published post
        self.published_post = Post.objects.create(
            title='Getting Started with AWS',
            slug='getting-started-with-aws',
            author='Ripon Jony Roy',
            category=category,
            excerpt='An intro to AWS.',
            body='Full body content about AWS cloud services.',
            published=True,
            published_at=datetime.datetime(2024, 1, 15, tzinfo=datetime.timezone.utc),
        )
        self.published_post.tags.add(tag)

        # Unpublished post
        self.unpublished_post = Post.objects.create(
            title='Draft Post',
            slug='draft-post',
            author='Ripon Jony Roy',
            body='This is a draft.',
            published=False,
        )

    def test_published_posts_list_returns_200(self):
        response = self.client.get('/api/posts/')
        self.assertEqual(response.status_code, 200)

    def test_published_posts_list_contains_published_post(self):
        response = self.client.get('/api/posts/')
        data = response.json()
        results = data.get('results', data)
        slugs = [p['slug'] for p in results]
        self.assertIn('getting-started-with-aws', slugs)

    def test_unpublished_posts_excluded_from_list(self):
        response = self.client.get('/api/posts/')
        data = response.json()
        results = data.get('results', data)
        slugs = [p['slug'] for p in results]
        self.assertNotIn('draft-post', slugs)

    def test_post_detail_by_slug_returns_200(self):
        response = self.client.get('/api/posts/getting-started-with-aws/')
        self.assertEqual(response.status_code, 200)

    def test_post_detail_contains_body(self):
        response = self.client.get('/api/posts/getting-started-with-aws/')
        data = response.json()
        self.assertIn('body', data)
        self.assertGreater(len(data['body']), 0)

    def test_categories_list_returns_200(self):
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, 200)

    def test_tags_list_returns_200(self):
        response = self.client.get('/api/tags/')
        self.assertEqual(response.status_code, 200)
