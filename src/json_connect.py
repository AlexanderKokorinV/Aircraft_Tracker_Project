import os
import json
from src.abstracts import BaseStorage
from typing import List, Dict, Any

class JSONConnector(BaseStorage):
    """Класс для сохранения данных о самолетах в JSON-файл"""

    def __init__(self, file_path: str = "data/aircrafts.json") -> None:
        """Конструктор для работы с JSON-файлами"""
        self.__file_path = file_path # Приватный атрибут со значением по умолчанию

        # Создаем директорию, если ее нет
        directory = os.path.dirname(self.__file_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        # Инициализируем файл, если его нет
        if not os.path.exists(self.__file_path):
            self._save_all([])

    @property
    def file_path(self) -> str:
        """Геттер для безопасного получения пути к файлу"""
        return self.__file_path

    def _load_all(self) -> List[Dict[str, Any]]:
        """Метод для чтения данных из файла JSON"""
        with open(self.__file_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_all(self, data: List[Dict[str, Any]]) -> None:
        """Метод для записи данных в файл JSON"""
        with open(self.__file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        """Метод для добавления информации о самолете в хранилище"""
        data = self._load_all()
        # Проверка на дубликаты перед добавлением
        if not any(item["aircraft_id"] == aircraft_data["aircraft_id"] for item in data):
            data.append(aircraft_data)
            self._save_all(data)

    def get_aircrafts(self, criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Метод для получения списка самолетов по критериям"""
        data = self._load_all()
        # Фильтрация: проверяем совпадение всех переданных критериев
        return [
            item for item in data
            if all(item.get(k) == v for k, v in criteria.items())
        ]

    def remove_aircraft(self, aircraft_id: str) -> None:
        """Метод для удаления информации о самолете по его уникальному ID (ICAO24)"""
        data = self._load_all()
        new_data = [item for item in data if item["aircraft_id"] != aircraft_id]
        self._save_all(new_data)