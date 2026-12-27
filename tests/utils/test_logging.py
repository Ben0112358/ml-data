import logging


def test_setup_logging_runs(ml_data_env):
    from ml_data.utils.logging import setup_logging

    setup_logging()


def test_setup_logging_creates_missing_logs_dir(ml_data_env, tmp_path):
    from ml_data.utils.logging import setup_logging

    logger = logging.getLogger()
    saved = logger.handlers[:]
    logger.handlers.clear()
    try:
        setup_logging()
    finally:
        for h in logger.handlers[:]:
            if h not in saved:
                h.close()
                logger.removeHandler(h)
        for h in saved:
            if h not in logger.handlers:
                logger.addHandler(h)

    assert (tmp_path / "logs" / "data" / "log_smoke_suffix.log").is_file()
