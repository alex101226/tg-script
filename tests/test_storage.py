from src.storage import MessageStore


def test_mark_processed_returns_true_once(tmp_path) -> None:
    store = MessageStore(tmp_path / "messages.sqlite3")
    try:
        assert store.has_processed(100, 200) is False
        assert store.mark_processed(100, 200) is True
        assert store.has_processed(100, 200) is True
        assert store.mark_processed(100, 200) is False
    finally:
        store.close()
