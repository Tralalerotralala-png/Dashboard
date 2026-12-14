import pandas as pd
import pytest

from app import histogram, load_data, scatter


def test_load_data_rejects_missing_dataset(tmp_path):
    with pytest.raises(ValueError, match='Dataset not found'):
        load_data(tmp_path)


def test_load_data_validates_required_columns(tmp_path):
    (tmp_path / 'vehicles_us.csv').write_text('price,odometer\n100,10\n', encoding='utf-8')
    with pytest.raises(ValueError, match='missing required columns'):
        load_data(tmp_path)


def test_charts_accept_valid_rows():
    data = pd.DataFrame({
        'odometer': [10_000, 20_000, None],
        'price': [5_000, 10_000, 7_000],
        'type': ['sedan', 'suv', 'sedan'],
    })
    assert histogram(data).data
    assert scatter(data).data
