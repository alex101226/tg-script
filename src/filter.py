from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FilterResult:
    matched: bool
    matched_keywords: list[str]
    excluded_keyword: str | None = None


class KeywordFilter:
    def __init__(self, include_keywords: list[str], exclude_keywords: list[str]) -> None:
        self.include_keywords = [_normalize_keyword(item) for item in include_keywords if item.strip()]
        self.exclude_keywords = [_normalize_keyword(item) for item in exclude_keywords if item.strip()]

    def match(self, text: str | None) -> FilterResult:
        normalized_text = _normalize_text(text or "")
        if not normalized_text:
            return FilterResult(matched=False, matched_keywords=[])

        for keyword in self.exclude_keywords:
            if keyword in normalized_text:
                return FilterResult(
                    matched=False,
                    matched_keywords=[],
                    excluded_keyword=keyword,
                )

        matched_keywords = [
            keyword for keyword in self.include_keywords if keyword in normalized_text
        ]
        return FilterResult(
            matched=bool(matched_keywords),
            matched_keywords=matched_keywords,
        )


def _normalize_text(value: str) -> str:
    return "".join(value.lower().split())


def _normalize_keyword(value: str) -> str:
    return _normalize_text(value)
