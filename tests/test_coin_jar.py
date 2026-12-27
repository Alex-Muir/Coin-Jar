import pytest
from unittest.mock import patch, MagicMock
from coin_jar import CoinJar
from database_manager import DatabaseManager


@pytest.fixture
def cj():
    with patch("coin_jar.DatabaseManager", lambda: DatabaseManager(":memory:")):
        jar = CoinJar()
        yield jar
        jar.dm.close()

def test_user_selection_add_income(cj):
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj.dm.get_valid_category_ids_names = MagicMock(return_value=[(9, "Paycheck")])
    cj.g.get_input_data = MagicMock(return_value=("2024-02-09", 19.99, 9, "Paycheck"))
    cj.dm.insert_data = MagicMock()

    with patch('builtins.input', side_effect=['1', '0']), pytest.raises(SystemExit):
        cj._user_selection()

    cj.dm.get_valid_category_ids_names.assert_called_once_with(group="income")
    cj.g.get_input_data.assert_called_once_with([(9, "Paycheck")], group="income")
    cj.dm.insert_data.assert_called_once_with(
        ("2024-02-09", 19.99, 9, "Paycheck"),
        group="income"
    )
