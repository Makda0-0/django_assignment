from django.test import TestCase

class BlogTests(TestCase):
    def test_blog_home(self):
        response = self.client.get('/blog/home/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello Blog")

    def test_welcome_cbv(self):
        response = self.client.get('/blog/welcome/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome to Django CBV")

    def test_post_titles_no_posts(self):
        response = self.client.get('/blog/posts/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No posts yet.")