from typing import Any

class Aircraft:
    """Класс для представления информации о самолетах"""

    # Определяем фиксированный набор атрибутов
    __slots__ = ("aircraft_id", "aircraft_name", "reg_country", "velocity", "altitude")

    def __init__(self, aircraft_id: str, aircraft_name: str, reg_country: str, velocity: float, altitude: float) -> None:
        """Конструктор для представления информации о самолетах"""

        # Валидация данных при инициализации
        self.__validate(aircraft_id, aircraft_name, reg_country, velocity, altitude)

        self.aircraft_id = aircraft_id # ICAO24 — уникальный идентификатор борта
        self.aircraft_name = aircraft_name # Callsign — позывной рейса
        self.reg_country = reg_country # Страна регистрации ВС
        self.velocity = velocity # горизонтальная скорость (м/с)
        self.altitude = altitude # геометрическая высота (м)


    def __validate(self, id: Any, name: Any, country: Any, vel: Any, alt: Any) -> None:
        """Метод для проверки (валидации) типов входных данных"""

        if not isinstance(id, str) or not id:
            raise ValueError("ICAO24 должен быть непустой строкой")
        if not isinstance(name, str) or not name:
            raise ValueError("Позывной должен быть непустой строкой")
        if not isinstance(country, str) or not country:
            raise ValueError("Страна должна быть непустой строкой")
        if not isinstance(vel, (int, float)) or vel < 0:
            raise ValueError("Скорость должна быть положительным числом")
        if not isinstance(alt, (int, float)) or alt < 0:
            raise ValueError("Высота должна быть положительным числом")

    def __str__(self) -> str:
        """Метод для строкового представления информации о самолете"""
        return f"Рейс {self.aircraft_id} {self.aircraft_name} {self.reg_country}, Высота: {self.altitude} м, Скорость: {self.velocity} м/с"

    def __repr__(self) -> str:
        """Техническое представление для отладки и списков"""
        return f"Aircraft(aircraft_id='{self.aircraft_id}', aircraft_name='{self.aircraft_name}'), reg_country='{self.reg_country}', velocity='{self.velocity}', altitude='{self.altitude}'"

    def __gt__(self, other: Aircraft) -> bool:
        """Метод сравнения: текущий самолет быстрее другого"""
        if not isinstance(other, Aircraft):
            raise TypeError("Сравнение возможно только с объектами класса Aircraft")
        return self.velocity > other.velocity

    def __lt__(self, other: Aircraft) -> bool:
        """Метод сравнения: текущий самолет медленнее другого"""
        if not isinstance(other, Aircraft):
            raise TypeError("Сравнение возможно только с объектами класса Aircraft")
        return self.velocity < other.velocity

    def is_higher_than(self, other: Aircraft) -> bool:
        """Метод сравнения высоты полета"""
        if not isinstance(other, Aircraft):
            raise TypeError("Сравнение возможно только с объектами класса Aircraft")
        return self.altitude > other.altitude
