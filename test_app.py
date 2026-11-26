import unittest

from app import app


class HomePageTest(unittest.TestCase):
    def test_homepage_renders_saas_template(self):
        response = app.test_client().get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Your work,", response.data)
        self.assertIn(b"minus the", response.data)
        self.assertIn(b"spreadsheet", response.data)
        self.assertIn(b"https://cdn.tailwindcss.com", response.data)
        self.assertNotIn(b"A calmer way to get things done", response.data)
        self.assertIn(b"prefers-reduced-motion", response.data)
        self.assertIn(b"fade-in", response.data)


if __name__ == "__main__":
    unittest.main()
