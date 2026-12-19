from locust import HttpUser, between, task, events
import random
import uuid
import logging
import requests

PLAYERS_NUMBER = range(1,101)

class AmazingWOWPlayers(HttpUser):
    wait_time=between(1, 3)
    host = 'http://localhost:8000'

    def on_start(self):
        self.player_id= random.choice(PLAYERS_NUMBER)
        self.last_match_id = None

    @task(5)
    def get_profile(self):
        self.client.get(f"/players/{self.player_id}", name='/players/[id]')

    @task(4)
    def get_statistic(self):
        self.client.get(f"/players/{self.player_id}/stats", name='/players/[id]/stats')

    @task(3)
    def get_leaderboard(self):
        self.client.get('/leaderboard')

    @task(2)
    def player_search(self):
        username= f"player_{self.player_id}"
        self.client.get(f'/players/search/{username}', name = "/players/search/[player_id]")

    @task(2)
    def get_match_history(self):
        self.client.get("/matches", params={"player_id": self.player_id}, name ="/matches?player_id=[id]")

    @task(2)
    def play_match(self):
        opponent = random.choice([i for i in PLAYERS_NUMBER if i!= self.player_id])
        response = self.client.post("/matches", params={"player1_id": self.player_id,
                                                        "player2_id":opponent}, name="/matches [create]")
        if response.ok:
            self.last_match_id = response.json()["match_id"]

    @task(1)
    def get_the_last_match(self):
        if self.last_match_id is None:
            return
        self.client.get(f"/matches/{self.last_match_id}", name="/matches/[id]")

    @task(1)
    def register_player(self):
        self.client.post("/players", json={"username": f"load_{uuid.uuid4().hex}"}, name="/players [create]")


@events.test_start.add_listener
def check_server_is_on(environment, **kwargs):
    host=AmazingWOWPlayers.host
    try:
        responce=requests.get(f"{host}/health", timeout=3)
        responce.raise_for_status()
        logging.info("Server is up: %s", responce.json())
    except requests.RequestException as e:
        logging.error("Server %s is not available %s, Test has stopped,", host, e)
        environment.process_exit_code=2
        environment.runner.quit()