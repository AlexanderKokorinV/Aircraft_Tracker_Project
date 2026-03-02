from typing import Any

import requests

from src.abstracts import BaseAPI


class OpenSkyAPI(BaseAPI):
    """Класс для работы с авиатрафиком"""

    def __init__(self) -> None:
        """Передает конкретный URL в конструктор абстрактного класса BaseAPI"""
        super().__init__("https://opensky-network.org/api/states/all?")

    def _connect(self) -> Any:
        """Приватный метод для проверки доступности API"""
        try:
            response = requests.get("https://opensky-network.org/api/states/all?", timeout=5)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def get_data(self, coords: str) -> dict:
        """Получает данные о самолетах в заданном квадрате координат"""

        params = {
            "lamin": coords["lamin"],
            "lamax": coords["lamax"],
            "lomin": coords["lomin"],
            "lomax": coords["lomax"],
        }

        response = requests.get(self.url, params=params)

        if response.status_code != 200:
            return {}

        data = response.json()

        states = data.get("states", {})
        return states if states else {}
