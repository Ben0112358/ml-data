import pathlib as pl
import yaml
import os

ENV_VAR_ML_HOMELAB_ROOT = pl.Path(os.environ["ML_HOMELAB_ROOT"])
ENV_VAR_OUTPUT_SUFFIX = os.environ["OUTPUT_SUFFIX"]

ENV_VAR_CONFIG_PATH = os.environ.get("CONFIG_PATH")

CONFIG = {}
if ENV_VAR_CONFIG_PATH and pl.Path(ENV_VAR_CONFIG_PATH).exists():
    with open(ENV_VAR_CONFIG_PATH) as f:
        CONFIG = yaml.safe_load(f)

RAW_DATA_DIR = pl.Path(
    CONFIG.get("paths", {}).get("raw_data")
    or (ENV_VAR_ML_HOMELAB_ROOT / os.environ.get("RAW_DATA_DIR", ""))
)
CLEAN_DATA_DIR = pl.Path(
    CONFIG.get("paths", {}).get("clean_data")
    or (ENV_VAR_ML_HOMELAB_ROOT / os.environ.get("CLEAN_DATA_DIR", ""))
)
LOGS_DIR = pl.Path(
    CONFIG.get("paths", {}).get("data_logs")
    or (ENV_VAR_ML_HOMELAB_ROOT / os.environ.get("LOGS_DIR", ""))
)

for var_name, config_key in [
    ("RAW_DATA_DIR", "raw_data"),
    ("CLEAN_DATA_DIR", "clean_data"),
    ("LOGS_DIR", "data_logs"),
]:
    if not (
        CONFIG.get("paths", {}).get(config_key) or os.environ.get(var_name)
    ):
        raise RuntimeError(
            f"{var_name} must be set in CONFIG_PATH or "
            f"as an environment variable."
        )
