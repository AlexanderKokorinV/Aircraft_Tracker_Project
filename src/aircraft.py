from typing import Any


class Aircraft:
    """Класс для представления информации о самолетах"""

    # Определяем фиксированный набор атрибутов
    __slots__ = ("__aircraft_id", "__aircraft_name", "__reg_country", "__velocity", "__altitude")

    def __init__(
        self, aircraft_id: str, aircraft_name: str, reg_country: str, velocity: float, altitude: float
    ) -> None:
        """Конструктор для представления информации о самолетах"""

        # Валидация данных при инициализации
        self.__validate(aircraft_id, aircraft_name, reg_country, velocity, altitude)

        self.__aircraft_id = aircraft_id  # ICAO24 — уникальный идентификатор борта
        self.__aircraft_name = aircraft_name  # Callsign — позывной рейса
        self.__reg_country = reg_country  # Страна регистрации ВС
        self.__velocity = velocity  # горизонтальная скорость (м/с)
        self.__altitude = altitude  # геометрическая высота (м)

    def __validate(self, id: Any, name: Any, country: Any, vel: Any, alt: Any) -> None:
        """Приватный метод для проверки (валидации) типов входных данных"""

        if not isinstance(id, str) or not id:
            raise ValueError("ICAO24 должен быть непустой строкой")
        if not isinstance(name, str) or not name:
            raise ValueError("Позывной должен быть непустой строкой")
        if not isinstance(country, str) or not country:
            raise ValueError("Страна должна быть непустой строкой")
        if not isinstance(vel, (int, float)) or vel < 0:
            raise ValueError("Скорость должна быть положительным числом")
        if not isinstance(alt, (int, float)):
            raise TypeError("Высота должна быть числом")

    # Геттеры для доступа к приватным данным
    @property
    def aircraft_id(self) -> str:
        """Геттер для доступа к ICAO24 — уникальный идентификатор борта"""
        return self.__aircraft_id

    @property
    def aircraft_name(self) -> str:
        """Геттер для доступа к позывному"""
        return self.__aircraft_name

    @property
    def reg_country(self) -> str:
        """Геттер для доступа к стране регистрации"""
        return self.__reg_country

    @property
    def velocity(self) -> float:
        """Геттер для доступа к горизонтальной скорости"""
        return self.__velocity

    @property
    def altitude(self) -> float:
        """Геттер для доступа к геометрической высоте"""
        return self.__altitude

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
