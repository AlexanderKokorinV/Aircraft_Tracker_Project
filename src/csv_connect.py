from typing import Any, Dict, List

from src.abstracts import BaseStorage


class CSVConnector(BaseStorage):
    """Класс для работы с CSV-файлами (Заглушка)"""

    def __init__(self, file_path: str = "data/aircrafts.csv") -> None:
        """Конструктор для работы с CSV-файлами"""
        self.file_path = file_path

    def add_aircraft(self, airplane_data: Dict[str, Any]) -> None:
        # Логика записи строки в CSV
        pass

    def get_aircrafts(self, criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        # Логика чтения и фильтрации CSV
        return []

    def remove_aircraft(self, aircraft_id: str) -> None:
        # Логика удаления строки из CSV
        pass
