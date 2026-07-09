from src.config import load_config


def test_load_config_reads_expected_values(tmp_path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        """
listen:
  chats:
    - "@jobs"
notify:
  target: me
  mode: realtime
filter:
  include_keywords:
    - 远程
    - 前端
  exclude_keywords:
    - 成人视频
storage:
  sqlite_path: data/test.sqlite3
""",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.listen.chats == ["@jobs"]
    assert config.notify.target == "me"
    assert config.notify.mode == "realtime"
    assert config.filter.include_keywords == ["远程", "前端"]
    assert config.filter.exclude_keywords == ["成人视频"]
    assert str(config.storage.sqlite_path) == "data/test.sqlite3"


def test_load_config_rejects_unsupported_notify_mode(tmp_path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        """
notify:
  mode: digest
""",
        encoding="utf-8",
    )

    try:
        load_config(config_path)
    except ValueError as exc:
        assert "notify.mode" in str(exc)
    else:
        raise AssertionError("Expected unsupported notify.mode to raise ValueError.")
