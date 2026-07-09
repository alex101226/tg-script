from src.filter import KeywordFilter


def build_filter() -> KeywordFilter:
    return KeywordFilter(
        include_keywords=["远程", "前端", "ai前端"],
        exclude_keywords=["成人视频", "成人 视频"],
    )


def test_remote_frontend_message_matches() -> None:
    result = build_filter().match("远程前端岗位招聘")

    assert result.matched is True
    assert "远程" in result.matched_keywords
    assert "前端" in result.matched_keywords


def test_ai_frontend_message_matches() -> None:
    result = build_filter().match("ai前端 远程机会")

    assert result.matched is True
    assert "ai前端" in result.matched_keywords


def test_backend_message_does_not_match() -> None:
    result = build_filter().match("普通后端招聘")

    assert result.matched is False


def test_excluded_message_does_not_match() -> None:
    result = build_filter().match("前端 成人视频")

    assert result.matched is False
    assert result.excluded_keyword == "成人视频"


def test_excluded_message_ignores_spaces() -> None:
    result = build_filter().match("前端 成人 视频")

    assert result.matched is False
