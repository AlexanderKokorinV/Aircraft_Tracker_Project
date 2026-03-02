from src.excel_connect import ExcelConnector


def test_csv_connector_stubs() -> None:
    """Тест, что заглушка ExcelConnector существует и не падает при вызове"""
    excel_conn = ExcelConnector("test.xlsx")
    # Методы-заглушки возвращают None или пустой список по умолчанию
    assert excel_conn.add_aircraft({"test": "data"}) is None
    assert excel_conn.get_aircrafts({}) == []
