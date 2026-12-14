import pandas as pd
from app import histogram, scatter

def test_histogram():
    df = pd.DataFrame({'odometer': [10000, 20000, None], 'price': [5000, 10000, 15000], 'type': ['SUV', 'sedan', 'SUV']})
    fig = histogram(df)
    assert fig is not None

def test_scatter():
    df = pd.DataFrame({'odometer': [10000, 20000, None], 'price': [5000, 10000, 15000], 'type': ['SUV', 'sedan', 'SUV']})
    fig = scatter(df)
    assert fig is not None
