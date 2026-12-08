"""Run Locust with credentials from a disposable Taskey test account."""

import os

from locust import HttpUser, task, between

TEST_EMAIL = os.environ.get("TASKEY_TEST_EMAIL")
TEST_PASSWORD = os.environ.get("TASKEY_TEST_PASSWORD")
if not TEST_EMAIL or not TEST_PASSWORD:
    raise RuntimeError(
        "Set both TASKEY_TEST_EMAIL and TASKEY_TEST_PASSWORD "
        "to the credentials of a disposable Taskey test account."
    )


class TaskeyUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        response = self.client.post(
            "/login",
            data={
                "email": TEST_EMAIL,
                "password": TEST_PASSWORD
            },
            allow_redirects=True
        )

        print("LOGIN STATUS:", response.status_code)

    @task(3)
    def get_tasks(self):
        self.client.get("/profile/upcoming", allow_redirects=True)

    @task(1)
    def create_task(self):
        self.client.post("/profile/create", data={
            "task_name": "Load Test Task",
            "title": "Testing",
            "task_description": "Testing load",
            "priority": "low",
            "due_date": "2026-06-01",
            "group_name": "test"
        }, allow_redirects=True)