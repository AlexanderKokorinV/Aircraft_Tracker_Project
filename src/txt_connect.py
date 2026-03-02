from typing import Any, Dict, List

from src.abstracts import BaseStorage


class TXTConnector(BaseStorage):
    """Класс-коннектор для работы с простыми текстовыми файлами (Заглушка)"""

    def __init__(self, file_path: str = "data/aircrafts.txt") -> None:
        """Конструктор для работы с TXT-файлами"""
        self.file_path = file_path

    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        # Логика формирования строки и записи в .txt
        pass

    def get_aircrafts(self, criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        # Логика чтения и фильтрации .txt
        return []

    def remove_aircraft(self, aircraft_id: str) -> None:
        # Логика удаления строки из .txt
        pass
