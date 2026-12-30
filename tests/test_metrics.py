
import pandas as pd
import pytest

from metrics.measures import (
    complaint_volume,
    median_time_to_close,
    percentile_90_time_to_close,
    open_backlog,
    share_closed_within_time,
)


def sample_data():
    return pd.DataFrame({
        "is_closed": [True, True, True, False],
        "closure_hours": [2.0, 4.0, 10.0, None],
        "allowed_hours": [3.0, 5.0, 8.0, None],
    })


def test_complaint_volume():
    df = sample_data()
    assert complaint_volume(df) == 4


def test_median_time_to_close():
    df = sample_data()
    assert median_time_to_close(df) == 4.0


def test_percentile_90_time_to_close():
    df = sample_data()
    assert percentile_90_time_to_close(df) == pytest.approx(8.8)


def test_open_backlog():
    df = sample_data()
    assert open_backlog(df) == 1


def test_share_closed_within_time():
    df = sample_data()
    assert share_closed_within_time(df) == pytest.approx(66.6666667)
