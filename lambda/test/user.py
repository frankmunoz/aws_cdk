import pytest
from domain.user import get_user
from unittest.mock import MagicMock


def test_get_user_by_id_in_range():
    mock_table = MagicMock()
    mock_table.get_item.return_value = {"Item": {"id": "1", "name": "Test User"}}
    result = get_user(user_id="1", table=mock_table)
    assert result.get("Item",{}).get("id") == "1"

def test_get_user_by_id_out_range():
    mock_table = MagicMock()
    mock_table.get_item.return_value = {"Item": {"id": "11", "name": "Test User"}}
    with pytest.raises(AttributeError):
        result = get_user(user_id="11", table=mock_table)
    