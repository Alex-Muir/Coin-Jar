import pytest
from unittest.mock import patch, MagicMock

import coin_jar


@pytest.fixture
def cj():
    with patch("coin_jar.DatabaseManager", lambda: DatabaseManager(":memory:")):
        coin_jar = CoinJar()
        yield coin_jar

