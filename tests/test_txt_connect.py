from src.txt_connect import TXTConnector


def test_csv_connector_stubs() -> None:
    """Тест, что заглушка TXTConnector существует и не падает при вызове"""
    txt_conn = TXTConnector("test.txt")
    # Методы-заглушки возвращают None или пустой список по умолчанию
    assert txt_conn.add_aircraft({"test": "data"}) is None
    assert txt_conn.get_aircrafts({}) == []
