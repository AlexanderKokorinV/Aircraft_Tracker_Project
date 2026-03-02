from typing import Any, Dict, List

from src.abstracts import BaseStorage


class ExcelConnector(BaseStorage):
    """Класс-коннектор для работы с таблицами Excel"""

    def __init__(self, file_path: str = "data/aircrafts.xlsx") -> None:
        """Конструктор для работы с XLSX-файлами"""
        self.file_path = file_path

    def add_aircraft(self, aircraft_data: Dict[str, Any]) -> None:
        # Логика записи строки в excel
        # Здесь будет использование библиотеки openpyxl
        pass

    def get_aircrafts(self, criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
        # Логика чтения и фильтрации excel
        return []

    def remove_aircraft(self, aircraft_id: str) -> None:
        # Логика удаления строки из excel
        pass
