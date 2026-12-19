import importlib

import pytest
import yaml


@pytest.mark.parametrize(
    "var_name", ["RAW_DATA_DIR", "CLEAN_DATA_DIR", "LOGS_DIR"]
)
def test_config_raises_when_dir_unset(ml_data_env, monkeypatch, var_name):
    import ml_data.config as config

    monkeypatch.delenv("CONFIG_PATH", raising=False)
    monkeypatch.delenv(var_name)
    with pytest.raises(RuntimeError, match=var_name):
        importlib.reload(config)


def test_config_loads_dirs_from_config_path(
    ml_data_env, monkeypatch, tmp_path
):
    import ml_data.config as config

    raw_dir = tmp_path / "yaml_raw"
    clean_dir = tmp_path / "yaml_clean"
    logs_dir = tmp_path / "yaml_logs"
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        yaml.safe_dump(
            {
                "paths": {
                    "raw_data": str(raw_dir),
                    "clean_data": str(clean_dir),
                    "data_logs": str(logs_dir),
                }
            }
        ),
        encoding="utf-8",
    )

    monkeypatch.setenv("CONFIG_PATH", str(cfg_file))
    for var_name in ("RAW_DATA_DIR", "CLEAN_DATA_DIR", "LOGS_DIR"):
        monkeypatch.delenv(var_name)

    importlib.reload(config)

    assert config.RAW_DATA_DIR == raw_dir
    assert config.CLEAN_DATA_DIR == clean_dir
    assert config.LOGS_DIR == logs_dir


def test_config_path_takes_precedence_over_env_vars(
    ml_data_env, monkeypatch, tmp_path
):
    import ml_data.config as config

    raw_dir = tmp_path / "yaml_raw"
    clean_dir = tmp_path / "yaml_clean"
    logs_dir = tmp_path / "yaml_logs"
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        yaml.safe_dump(
            {
                "paths": {
                    "raw_data": str(raw_dir),
                    "clean_data": str(clean_dir),
                    "data_logs": str(logs_dir),
                }
            }
        ),
        encoding="utf-8",
    )

    monkeypatch.setenv("CONFIG_PATH", str(cfg_file))
    importlib.reload(config)

    assert config.RAW_DATA_DIR == raw_dir
    assert config.CLEAN_DATA_DIR == clean_dir
    assert config.LOGS_DIR == logs_dir


def test_config_falls_back_to_env_when_config_path_missing(
    ml_data_env, monkeypatch, tmp_path
):
    import ml_data.config as config

    monkeypatch.setenv("CONFIG_PATH", str(tmp_path / "does_not_exist.yaml"))
    importlib.reload(config)

    assert config.RAW_DATA_DIR == tmp_path / "data/raw"
    assert config.CLEAN_DATA_DIR == tmp_path / "data/clean"
    assert config.LOGS_DIR == tmp_path / "logs/data"


def test_config_merges_partial_config_path_with_env_vars(
    ml_data_env, monkeypatch, tmp_path
):
    import ml_data.config as config

    raw_dir = tmp_path / "yaml_raw"
    cfg_file = tmp_path / "config.yaml"
    cfg_file.write_text(
        yaml.safe_dump({"paths": {"raw_data": str(raw_dir)}}),
        encoding="utf-8",
    )

    monkeypatch.setenv("CONFIG_PATH", str(cfg_file))
    monkeypatch.delenv("RAW_DATA_DIR")
    importlib.reload(config)

    assert config.RAW_DATA_DIR == raw_dir
    assert config.CLEAN_DATA_DIR == tmp_path / "data/clean"
    assert config.LOGS_DIR == tmp_path / "logs/data"
