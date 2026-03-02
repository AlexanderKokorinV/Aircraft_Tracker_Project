from pathlib import Path

import pytest

from src.aircraft import Aircraft
from src.json_connect import JSONConnector
from src.nominatim_api import NominatimAPI
from src.opensky_api import OpenSkyAPI


@pytest.fixture
def nominatim_api() -> NominatimAPI:
    """Фикстура для тестирования NominatimAPI"""
    return NominatimAPI()


@pytest.fixture
def opensky_api() -> OpenSkyAPI:
    """Фикстура для тестирования OpenSkyAPI"""
    return OpenSkyAPI()


@pytest.fixture
def plane_fast_high() -> Aircraft:
    """Фикстура быстрого и летящего высоко самолета"""
    return Aircraft("4b1812", "SWR438", "Switzerland", 300.0, 10000.0)


@pytest.fixture
def plane_slow_low() -> Aircraft:
    """Фикстура медленного и летящего низко самолета"""
    return Aircraft("a3b451", "CND123", "Canada", 150.0, 5000.0)


@pytest.fixture
def temp_json_file(tmp_path: Path) -> Path:
    """Фикстура возвращает временный путь для JSON файла"""
    return tmp_path / "test_airplanes.json"


@pytest.fixture
def connector(temp_json_file: str) -> JSONConnector:
    """Фикстура инициализирует коннектор с временным файлом"""
    return JSONConnector(str(temp_json_file))


@pytest.fixture
def sample_aircraft() -> dict:
    """Фикстура для данных тестового самолета"""
    return {
        "aircraft_id": "4b1812",
        "aircraft_name": "SWR438",
        "reg_country": "Switzerland",
        "velocity": 180.5,
        "altitude": 5000.0,
    }
