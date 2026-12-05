"""
locustfile.py - one virtual user hitting my local target (SIS 4).

Run it with the web UI:
    locust -f locustfile.py --host http://127.0.0.1:8000
Then open http://localhost:8089

Or headless, for the report: see run_levels.ps1
"""
import random

from locust import HttpUser, between, task


class ShopUser(HttpUser):
    # Think time: a real user pauses between actions. Average 1.0 s.
    wait_time = between(0.5, 1.5)

    @task(7)
    def list_items(self):
        # name= groups requests in the report into one row
        self.client.get("/items", name="GET /items")

    @task(3)
    def view_item(self):
        item_id = random.randint(1, 100)
        self.client.get(f"/items/{item_id}", name="GET /items/[id]")
