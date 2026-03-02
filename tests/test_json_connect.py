import json
from pathlib import Path

from src.json_connect import JSONConnector


def test_add_aircraft(connector: JSONConnector, temp_json_file: Path, sample_aircraft: dict) -> None:
    """Тест добавления самолета в файл"""
    connector.add_aircraft(sample_aircraft)

    # Проверяем, что файл реально создался и данные записаны правильно
    with open(temp_json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == 1
    assert data[0]["aircraft_id"] == "4b1812"


def test_add_duplicate_aircraft(connector: JSONConnector, sample_aircraft: dict) -> None:
    """Тест защиты от дубликатов по aircraft_id"""
    connector.add_aircraft(sample_aircraft)
    connector.add_aircraft(sample_aircraft)  # Повторное добавление

    # Внутренний метод должен вернуть список из 1 элемента
    assert len(connector._load_all()) == 1


def test_get_aircrafts_by_criteria(connector: JSONConnector, sample_aircraft: dict) -> None:
    """Тест фильтрации данных по критериям"""
    connector.add_aircraft(sample_aircraft)
    connector.add_aircraft({"aircraft_id": "abc123", "reg_country": "Germany"})

    # Ищем только швейцарские
    results = connector.get_aircrafts({"reg_country": "Switzerland"})

    assert len(results) == 1
    assert results[0]["aircraft_id"] == "4b1812"


def test_remove_airplane(connector: JSONConnector, sample_aircraft: dict) -> None:
    """Тест удаления самолета из файла"""
    connector.add_aircraft(sample_aircraft)
    connector.remove_aircraft("4b1812")

    assert len(connector._load_all()) == 0
