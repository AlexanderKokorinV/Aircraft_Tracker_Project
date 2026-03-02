from src.aircraft import Aircraft
from src.json_connect import JSONConnector
from src.nominatim_api import NominatimAPI
from src.opensky_api import OpenSkyAPI


def main() -> None:
    """Функция для взаимодействия с пользователем через консоль"""

    # Инициализируем сервисы
    geo_api = NominatimAPI()
    flight_api = OpenSkyAPI()
    storage = JSONConnector("data/response.json")

    print("Добро пожаловать в Flight Tracker!")

    country = input("Введите название страны на английском (например, Canada): ").strip()

    try:
        # 1. Получаем координаты через Nominatim API
        print(f"Определяем границы страны {country}...")
        coords = geo_api.get_data(country)

        # 2. Получаем самолеты через OpenSky API
        print("Запрашиваем данные о полетах...")
        raw_states = flight_api.get_data(coords)

        if not raw_states:
            print(f"В данный момент в небе над {country} нет активных самолетов.")
            return

        # Преобразуем данные в объекты Aircraft
        aircrafts = []
        for s in raw_states:
            # Индексы согласно API OpenSky: 0-aircraft_id, 1-aircraft_name, 2-country, 7-altitude, 9-velocity
            aircrafts.append(
                Aircraft(
                    aircraft_id=str(s[0]),
                    aircraft_name=str(s[1] or "N/A"),
                    reg_country=str(s[2]),
                    velocity=float(s[9] or 0.0),
                    altitude=float(s[7] or 0.0),
                )
            )

        while True:
            print("\nМеню пользователя")
            print("1. Показать ТОП-N самолетов по высоте")
            print("2. Найти самолеты по стране регистрации")
            print("3. Сохранить все найденные самолеты в файл")
            print("4. Выйти")

            choice = input("Выберите действие (1-4): ")

            if choice == "1":
                n = int(input("Сколько самолетов вывести? "))
                # Сортируем с помощью реализованного ранее метода is_higher_than или ключа
                top_flights = sorted(aircrafts, key=lambda x: x.altitude, reverse=True)[:n]
                print(f"\nТОП-{n} самых высоких полетов:")
                for i, plane in enumerate(top_flights, 1):
                    print(f"{i}. {plane}")

            elif choice == "2":
                search_country = input("Введите страну регистрации для фильтрации: ").strip()
                filtered = [p for p in aircrafts if p.reg_country.lower() == search_country.lower()]
                print(f"\nНайдено бортов из {search_country}: {len(filtered)}")
                for plane in filtered:
                    print(plane)

            elif choice == "3":
                for p in aircrafts:
                    # Преобразуем объект в словарь для сохранения
                    storage.add_aircraft(
                        {
                            "aircraft_id": p.aircraft_id,
                            "aircraft_name": p.aircraft_name,
                            "reg_country": p.reg_country,
                            "velocity": p.velocity,
                            "altitude": p.altitude,
                        }
                    )
                print(f"Данные успешно сохранены в {storage.file_path}")

            elif choice == "4":
                print("Завершение работы.")
                break
            else:
                print("Некорректный ввод, попробуйте снова.")

    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
