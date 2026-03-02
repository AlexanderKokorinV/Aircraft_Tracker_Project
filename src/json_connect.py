import os
import json
from src.abstracts import BaseStorage
from typing import List, Dict, Any

class JSONConnector(BaseStorage):
    """Класс для сохранения данных о самолетах в JSON-файл"""

    def __init__(self, file_path: str = "data/aircrafts.json") -> None:
        """Конструктор для работы с JSON-файлами"""
        self.file_path = file_path
        # Создаем папку и файл, если их нет
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _load_all(self) -> List[Dict[str, Any]]:
        """Метод для чтения данных из файла JSON"""
        with open(self.file_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_all(self, data: List[Dict[str, Any]]) -> None:
        """Метод для записи данных в файл JSON"""
        with open(self.file_path, 'w', encoding='utf-8') as f:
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