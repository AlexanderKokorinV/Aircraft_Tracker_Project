import pytest
from unittest.mock import patch, MagicMock

from src.nominatim_api import NominatimAPI


@patch("requests.get")
def test_nominatim_get_data_success(mock_get: MagicMock, nominatim_api: NominatimAPI) -> None:
    """Тест успешного получения координат страны"""

    mock_response = MagicMock()  # Имитируем ответ JSON от Nominatim
    mock_response.json.return_value = [{"boundingbox": ["50.0", "55.0", "30.0", "40.0"]}]
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    result = nominatim_api.get_data("Russia")

    assert result["lamin"] == 50.0
    assert result["lomax"] == 40.0
    mock_get.assert_called_once()


@patch("requests.get")
def test_nominatim_get_data_not_found(mock_get: MagicMock, nominatim_api: NominatimAPI) -> None:
    """Тест ситуации, когда страна не найдена"""
    mock_response = MagicMock()
    mock_response.json.return_value = []  # Пустой список от API
    mock_get.return_value = mock_response

    with pytest.raises(ValueError, match="Страна 'Strana' не найдена"):
        nominatim_api.get_data("Strana")




