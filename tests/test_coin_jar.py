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

@pytest.mark.parametrize("choice, group", [("1", "income"), ("2", "expense")])
def test_user_selection_add(cj, choice, group):
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj._add = MagicMock()

    with patch('builtins.input', side_effect=[choice, '0']), pytest.raises(SystemExit):
        cj._user_selection()

    cj._add.assert_called_once_with(group)

def test_user_selection_coin_jar_total_prints(cj, capsys):
    cj.dm.get_total_savings = MagicMock(return_value=0)

    with patch('builtins.input', side_effect=["0"]), pytest.raises(SystemExit):
        cj._user_selection()

    assert "Total in Coin Jar: 0" in capsys.readouterr().out

@pytest.mark.parametrize("choice, group", [("3", "income"), ("4", "expense")])
def test_user_selection_view(cj, choice, group):
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj._view = MagicMock()

    with patch('builtins.input', side_effect=[choice, '0']), pytest.raises(SystemExit):
        cj._user_selection()

    cj._view.assert_called_once_with(group)

@pytest.mark.parametrize("choice, group", [("5", "income"), ("6", "expense")])
def test_user_selection_delete(cj, choice, group):
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj._delete = MagicMock()

    with patch('builtins.input', side_effect=[choice, "0"]), pytest.raises(SystemExit):
        cj._user_selection()

    cj._delete.assert_called_once_with(group)

def test_user_selection_show_coin_jar(cj):         
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj._show_coin_jar = MagicMock()

    with patch('builtins.input', side_effect=["7", "0"]), pytest.raises(SystemExit):
        cj._user_selection()

    cj._show_coin_jar.assert_called_once()

def test_user_selection_exit(cj):
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj.dm.close = MagicMock()
    with patch('builtins.input', side_effect=["0"]), pytest.raises(SystemExit) as excinfo:
        cj._user_selection()

    assert "Goodbye, and happy saving!" in excinfo.value.code

def test_user_selection_invalid_input(cj, capsys):
    cj.dm.get_total_savings = MagicMock(return_value=0)

    with patch('builtins.input', side_effect=["9", "0"]), pytest.raises(SystemExit):
        cj._user_selection()

    assert "Please enter a valid selection" in capsys.readouterr().out

@pytest.mark.parametrize("group", ["income", "expense"])
def test_add(cj, group):
    cj.dm.get_valid_category_ids_names = MagicMock(return_value=[(9, "Paycheck")])
    cj.g.get_input_data = MagicMock(return_value=("2024-02-09", 19.99, 9, "Paycheck"))
    cj.dm.insert_data = MagicMock()

    cj._add(group)

    cj.dm.get_valid_category_ids_names.assert_called_once_with(group=group)
    cj.g.get_input_data.assert_called_once_with([(9, "Paycheck")], group=group)
    cj.dm.insert_data.assert_called_once_with(
        ("2024-02-09", 19.99, 9, "Paycheck"),
        group=group
    )

@pytest.mark.parametrize("group", ["income", "expense"])
def test_view(cj, group):
    cj.dm.select = MagicMock(
        return_value=[(1, "Paycheck", "2024-03-09", 19.99, group, "Test")]
    )
    cj.v.pie_chart = MagicMock()

    cj._view(group)

    cj.dm.select.assert_called_once_with(group=group)
    cj.v.pie_chart.assert_called_once_with(
        [(1, "Paycheck", "2024-03-09", 19.99, group, "Test")]
    )

@pytest.mark.parametrize("group", ["income", "expense"])
def test_delete(cj, group):
    cj.dm.display_for_delete = MagicMock(return_value={1, 2, 3})
    cj.g.get_delete_selection = MagicMock(return_value=2)
    cj.dm.delete = MagicMock()

    cj._delete(group)

    cj.dm.display_for_delete.assert_called_once_with(group=group)
    cj.g.get_delete_selection.assert_called_once_with({1, 2, 3})
    cj.dm.delete.assert_called_once_with(2, group=group)


def test_show_coin_jar(cj, capsys):
    data = {
        "line_graph_data": {"2024-09-02": 50, "2024-09-05": 85},
        "high": 85,
        "low": 50
    }
    cj.dm.get_total_savings = MagicMock(return_value=0)
    cj.dm.get_line_data = MagicMock(return_value=data)
    cj.v.line_graph = MagicMock()

    cj._show_coin_jar()

    assert "Total in Coin Jar: 0" in capsys.readouterr().out
    cj.dm.get_line_data.assert_called_once()
    cj.v.line_graph.assert_called_once_with(data)
