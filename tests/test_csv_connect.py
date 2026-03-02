from src.csv_connect import CSVConnector


def test_csv_connector_stubs() -> None:
    """Тест, что заглушка CSVConnector существует и не падает при вызове"""
    csv_conn = CSVConnector("test.csv")
    # Методы-заглушки возвращают None или пустой список по умолчанию
    assert csv_conn.add_aircraft({"test": "data"}) is None
    assert csv_conn.get_aircrafts({}) == []
