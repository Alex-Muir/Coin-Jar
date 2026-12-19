from unittest.mock import patch, MagicMock
import pytest
from visualizer import Visualizer

@pytest.fixture
def v():
    visualizer = Visualizer()
    yield visualizer

def test_labels(v):
    data = [
        ('Pay Check', '2026-04-01', 1200.0, 'income'), 
        ('Salary', '2026-04-15', 2500.0, 'income', 'First Paycheck!'), 
        ('Pay Check', '2026-04-29', 1200.0, 'income')
    ]

    labels = v._get_labels(data)
    assert labels == ['Pay Check', 'Salary'] 

def test_get_labels_with_empty_list(v):
    labels = v._get_labels([])
    assert labels == []

def test_get_sizes_single_row(v):
    data = [('Rent', '2026-05-02', 100.0, 'income', 'Test')] 
    assert v._get_sizes(data) == [100.0]

def test_pie_chart_with_empty_data(v):
    with patch('matplotlib.pyplot.show') as mock_show:
        v.pie_chart([])
    mock_show.assert_not_called()

def test_output_of_pie_chart_with_empty_data(v, capsys):
    v.pie_chart([])
    assert "No data to display yet" in capsys.readouterr().out

def test_pie_chart_with_all_zeros_for_sizes(v):
    data = [('Rent', '2025-06-06', 0), ('Groceries', '2025-06-08', 0)]
    with patch('matplotlib.pyplot.show') as mock_show:
        v.pie_chart(data)
    mock_show.assert_not_called()

def test_output_of_pie_chart_with_all_zeros_for_sizes(v, capsys):
    data = [('Rent', '2025-06-06', 0), ('Groceries', '2025-06-08', 0)]
    v.pie_chart(data)
    assert "No data to display yet" in capsys.readouterr().out

def test_pie_chart_with_valid_data(v):
    data = [('Rent', '2025-06-06', 100), ('Groceries', '2025-06-08', 20)]
    with patch('matplotlib.pyplot.show') as mock_show:
        v.pie_chart(data)
    mock_show.assert_called_once()

def test_line_graph_with_empty_line_graph_data(v, capsys):
    data = {"line_graph_data": {}}
    v.line_graph(data)
    assert "No data to display yet" in capsys.readouterr().out

def test_if_show_is_called_for_line_graph_with_empty_line_graph_data(v):
    data = {"line_graph_data": {}} 
    with patch('matplotlib.pyplot.show') as mock_show:
        v.line_graph(data)
    mock_show.assert_not_called()

def test_line_graph_with_valid_data(v):
    data = {
        "line_graph_data":{"2026-12-13": 50, "2026-12-15": 35, "2026-12-18": 100}, 
        "high": 100, 
        "low": 35,
    }

    mock_ax = MagicMock()
    with patch('visualizer.plt') as mock_plt:
        mock_plt.subplots.return_value = (MagicMock(), mock_ax)
        v.line_graph(data)
    mock_ax.plot.assert_called_once_with(
        ["2026-12-13", "2026-12-15", "2026-12-18"], 
        [50, 35, 100], 
        marker="o"
    )
    mock_ax.set_ylim.assert_called_once_with(25, 110)
    mock_plt.show.assert_called_once()
