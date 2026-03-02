import time

import requests

from src.abstracts import BaseAPI


class NominatimAPI(BaseAPI):
    """Класс для работы с географическими координатами (Nominatim)"""

    def __init__(self) -> None:
        """Передает конкретный URL в конструктор абстрактного класса BaseAPI"""
        super().__init__("https://nominatim.openstreetmap.org/search")

    def _connect(self) -> bool:
        """Приватный метод для проверки доступности API"""
        try:
            response = requests.get("https://nominatim.openstreetmap.org/search", timeout=5)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def get_data(self, country: str) -> dict:
        """Получает ограничивающий прямоугольник (boundingbox) страны"""
        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1,
        }  # Указываем параметры: в каком формате возвращать данные и максимальную длину списка стран в ответе

        response = requests.get(self.url, params=params_nominatim, headers=self.headers)

        time.sleep(1)  # Соблюдаем лимит: не более 1 запроса в секунду

        data = response.json()

        if not data:
            raise ValueError(f"Страна '{country}' не найдена")

        geo_coordinates = data[0].get("boundingbox")

        # Параметры для фильтрации самолетов по их географическим координатам
        return {
            "lamin": float(geo_coordinates[0]),
            "lamax": float(geo_coordinates[1]),
            "lomin": float(geo_coordinates[2]),
            "lomax": float(geo_coordinates[3]),
        }
