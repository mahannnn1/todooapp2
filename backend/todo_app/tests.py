from django.test import TestCase, Client
import json

class TaskApiTests(TestCase):
    """
    آزمون‌های خودکار API وظایف
    دیتابیس تست به‌طور خودکار توسط جنگو در یک فایل جداگانه (test_db) ساخته می‌شود.
    """
    def setUp(self):
        self.client = Client()
        self.base = "/api/tasks"
        
    def test_01_create_valid_task(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "خرید نان", "description": "از نانوایی"}),
            content_type="application/json")
        body = res.json()
        self.assertEqual(res.status_code, 201)
        self.assertTrue(body["success"])
        self.assertEqual(body["data"]["task"]["status_value"], False) 

    def test_02_create_empty_title(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "", "description": "x"}),
            content_type="application/json")
        self.assertEqual(res.status_code, 400)
        self.assertFalse(res.json()["success"])

    def test_03_create_title_200_chars(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "A"*200, "description": ""}),
            content_type="application/json")
        self.assertEqual(res.status_code, 201)
        self.assertTrue(res.json()["success"])

    def test_04_create_title_201_chars(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "A"*201, "description": ""}),
            content_type="application/json")
        self.assertEqual(res.status_code, 400)
        self.assertFalse(res.json()["success"])

    def test_05_create_desc_300_chars(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "ok", "description": "B"*300}),
            content_type="application/json")
        self.assertEqual(res.status_code, 201)
        self.assertTrue(res.json()["success"])

    def test_06_create_desc_301_chars(self):
        res = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "ok", "description": "B"*301}),
            content_type="application/json")
        self.assertEqual(res.status_code, 400)
        self.assertFalse(res.json()["success"])

    def test_07_get_tasks(self):
        self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "t1", "description": ""}),
            content_type="application/json")
        res = self.client.get(f"{self.base}/")
        body = res.json()
        self.assertTrue(body["success"])
        self.assertEqual(body["data"]["count"], 1)

    def test_08_update_existing(self):
        create = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "old", "description": ""}),
            content_type="application/json").json()
        tid = create["data"]["task"]["id"]
        res = self.client.post(f"{self.base}/{tid}/update/",
            data=json.dumps({"title": "new", "description": "d"}),
            content_type="application/json")
        self.assertTrue(res.json()["success"])
        self.assertEqual(res.json()["data"]["task"]["title"], "new")

    def test_09_update_nonexistent(self):
        res = self.client.post(f"{self.base}/99999/update/",
            data=json.dumps({"title": "x", "description": ""}),
            content_type="application/json")
        self.assertEqual(res.status_code, 404)
        self.assertFalse(res.json()["success"])

    def test_10_toggle_status(self):
        create = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "t", "description": ""}),
            content_type="application/json").json()
        tid = create["data"]["task"]["id"]
        res = self.client.post(f"{self.base}/{tid}/toggle/")
        self.assertTrue(res.json()["data"]["task"]["status_value"])

    def test_11_delete_existing(self):
        create = self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "t", "description": ""}),
            content_type="application/json").json()
        tid = create["data"]["task"]["id"]
        res = self.client.delete(f"{self.base}/{tid}/delete/")
        self.assertTrue(res.json()["success"])
        self.assertEqual(self.client.get(f"{self.base}/").json()["data"]["count"], 0)

    def test_12_data_persistence(self):
        self.client.post(f"{self.base}/create/",
            data=json.dumps({"title": "persist", "description": ""}),
            content_type="application/json")

        res = self.client.get(f"{self.base}/")
        titles = [t["title"] for t in res.json()["data"]["tasks"]]
        self.assertIn("persist", titles)