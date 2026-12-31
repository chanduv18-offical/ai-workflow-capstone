import unittest
from app import app

class TestAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

    def test_prediction_without_data(self):
        response = self.client.post(
            "/predict",
            json={}
        )
        self.assertEqual(response.status_code, 503)

if __name__ == "__main__":
    unittest.main()