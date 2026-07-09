from src.notifier import Notification, format_notification


def test_format_notification_contains_source_keywords_link_and_text() -> None:
    message = format_notification(
        Notification(
            source_title="招聘群",
            matched_keywords=["远程", "前端"],
            message_link="https://t.me/example/123",
            text="远程前端岗位招聘",
        )
    )

    assert "招聘群" in message
    assert "远程, 前端" in message
    assert "https://t.me/example/123" in message
    assert "远程前端岗位招聘" in message
