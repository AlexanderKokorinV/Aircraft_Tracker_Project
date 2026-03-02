import pytest

from src.aircraft import Aircraft


def test_aircraft_invalid_data() -> None:
    """Проверка вызова TypeError при неверных типах данных"""
    with pytest.raises(ValueError, match="Скорость должна быть положительным числом"):
        Aircraft("4b1812", "SWR", "CH", "быстро", 10000)


def test_aircraft_negative_values() -> None:
    """Проверка вызова ValueError при отрицательных числах"""
    with pytest.raises(ValueError) as e_info:
        Aircraft("4b1812", "SWR", "CH", -10.0, 5000.0)

    assert str(e_info.value) == "Скорость должна быть положительным числом"

    with pytest.raises(ValueError) as e_info:
        Aircraft("4b1812", "SWR", "CH", 200.0, -100.0)

    assert str(e_info.value) == "Высота должна быть положительным числом"


def test_aircraft_speed_comparison(plane_fast_high: Aircraft, plane_slow_low: Aircraft) -> None:
    """Тест магических методов __gt__ и __lt__ для скорости"""
    assert plane_fast_high > plane_slow_low
    assert plane_slow_low < plane_fast_high
    assert not (plane_slow_low > plane_fast_high)

def test_aircraft_comparison_type_error(plane_fast_high: Aircraft) -> None:
    """Проверка, что нельзя сравнивать самолет с другими типами"""
    with pytest.raises(TypeError):
        _ = plane_fast_high > "строка"


def test_aircraft_altitude_comparison(plane_fast_high: Aircraft, plane_slow_low: Aircraft) -> None:
    """Тест метода is_higher_than"""
    assert plane_fast_high.is_higher_than(plane_slow_low) is True
    assert plane_slow_low.is_higher_than(plane_fast_high) is False



def test_aircraft_slots() -> None:
    """Проверка, что __slots__ работает"""
    plane = Aircraft("4b1812", "SWR", "CH", 200, 5000)

    # Попытка добавить новый атрибут должна вызвать AttributeError
    with pytest.raises(AttributeError):
        plane.color = "white"