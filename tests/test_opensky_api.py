from unittest.mock import MagicMock, patch

from src.opensky_api import OpenSkyAPI


@patch("requests.get")
def test_opensky_connect_success(mock_get: MagicMock, opensky_api: OpenSkyAPI) -> None:
    """Тест успешного подключения к OpenSky"""
    mock_get.return_value.status_code = 200

    assert opensky_api._connect() is True


@patch("requests.get")
def test_opensky_get_data_empty(mock_get: MagicMock, opensky_api: OpenSkyAPI) -> None:
    """Тест получения данных, когда в небе нет самолетов"""
    mock_response = MagicMock()  # Имитируем ответ JSON от OpenSky
    mock_response.json.return_value = {"states": None}
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    coords = {"lamin": 0, "lamax": 1, "lomin": 0, "lomax": 1}

    assert opensky_api.get_data(coords) == []  # Пустой список от API
