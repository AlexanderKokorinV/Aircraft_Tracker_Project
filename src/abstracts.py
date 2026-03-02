from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseAPI(ABC):
    """Абстрактный класс для работы с внешними API"""

    @abstractmethod
    def __init__(self, url: str) -> None:
        """Конструктор для классов, работающих с API"""
        self.url = url
        self.headers = {"User-Agent": "test-app"}

    @abstractmethod
    def _connect(self) -> bool:
        """Приватный метод для проверки доступности API"""
        pass

    @abstractmethod
    def get_data(self, parameter: str) -> Any:
        """Метод для получения данных по параметру"""
        pass


class BaseStorage(ABC):
    """Абстрактный класс для работы с хранилищами данных о самолетах"""

    @abstractmethod
    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        """Метод для добавления информации о самолете в хранилище"""
        pass

    @abstractmethod
    def get_aircrafts(self, criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Метод для получения списка самолетов по критериям"""
        pass

    @abstractmethod
    def remove_aircraft(self, aircraft_id: str) -> None:
        """Метод для удаления информации о самолете по его уникальному ID (ICAO24)"""
        pass
