import pandas as pd

from ml_data.dummy_project.utils import generate_fake_raw_dummy_data


def test_generate_fake_raw_data_creates_missing_parent_directories(tmp_path):
    path = tmp_path / "data" / "raw" / "data_dummy.csv"
    generate_fake_raw_dummy_data(path=path)
    assert not pd.read_csv(path, index_col=0).empty
