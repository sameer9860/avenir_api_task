from unittest.mock import Mock, patch

from rest_framework.test import APITestCase


class PostAPITests(APITestCase):

    def setUp(self):
        self.mock_posts = [
            {
                "userId": 1,
                "id": 1,
                "title": "First post",
                "body": "This is a sample post with several words."
            },
            {
                "userId": 1,
                "id": 2,
                "title": "Second post",
                "body": "Another sample post for testing."
            },
            {
                "userId": 2,
                "id": 3,
                "title": "Third post",
                "body": "A different author wrote this post."
            }
        ]

    @patch("posts.services.requests.get")
    def test_post_list(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.mock_posts
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        response = self.client.get("/api/posts/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 3)
        self.assertIn("authorId", response.data[0])
        self.assertIn("wordCount", response.data[0])
        self.assertNotIn("id", response.data[0])

    @patch("posts.services.requests.get")
    def test_author_filter(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.mock_posts
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        response = self.client.get("/api/posts/?authorId=1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

        for post in response.data:
            self.assertEqual(post["authorId"], 1)

    @patch("posts.services.requests.get")
    def test_post_summary(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.mock_posts
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        response = self.client.get("/api/posts/summary/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["totalPosts"], 2)
        
        
    @patch("posts.services.requests.get")
    def test_invalid_author_id(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.mock_posts
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        response = self.client.get("/api/posts/?authorId=abc")

        self.assertEqual(response.status_code, 400)

    def test_body_truncation(self):
        from posts.services import transform_posts

        long_body = "word " * 30

        posts = [{
            "userId": 1,
            "id": 1,
            "title": "Long post",
            "body": long_body
        }]

        result = transform_posts(posts)

        self.assertEqual(len(result[0]["body"]), 100)
        self.assertEqual(result[0]["body"][-3:], "...")
        self.assertEqual(result[0]["wordCount"], 30)

    @patch("posts.services.requests.get")
    def test_summary_calculations(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.mock_posts
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        response = self.client.get("/api/posts/summary/")

        self.assertEqual(response.status_code, 200)

        author_one = next(
            item for item in response.data
            if item["authorId"] == 1
        )

        self.assertEqual(author_one["totalPosts"], 2)
        self.assertEqual(author_one["averageWordCount"], 6.5)    