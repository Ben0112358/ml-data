import importlib

import pytest


@pytest.mark.parametrize(
    "var_name", ["RAW_DATA_DIR", "CLEAN_DATA_DIR", "LOGS_DIR"]
)
def test_config_raises_when_dir_unset(ml_data_env, monkeypatch, var_name):
    import ml_data.config as config

    monkeypatch.delenv("CONFIG_PATH", raising=False)
    monkeypatch.delenv(var_name)
    with pytest.raises(RuntimeError, match=var_name):
        importlib.reload(config)
