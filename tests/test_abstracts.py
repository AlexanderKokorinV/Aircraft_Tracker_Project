import pytest
from src.abstracts import BaseAPI

def test_base_api():
    """Тест на то, что нельзя создать экземпляр абстрактного класса"""
    with pytest.raises(TypeError):
        BaseAPI("https://test.com")
