import re
from collections import Counter


TIME_SENSITIVE_WORDS = [
    "최신",
    "업데이트",
    "출시",
    "가격",
    "요금",
    "통계",
    "시장",
    "트렌드",
    "최근",
    "현재",
    "기준",
]


EVIDENCE_WORDS = [
    "출처",
    "보고서",
    "연구",
    "조사",
    "데이터",
    "통계",
    "사례",
    "인터뷰",
    "분석",
    "근거",
    "according to",
    "source",
]


FAQ_WORDS = ["FAQ", "Q.", "Q:", "질문", "자주 묻는", "무엇인가", "어떻게", "왜"]


STOP_WORDS = {
    "그리고",
    "하지만",
    "또한",
    "이를",
    "위해",
    "대한",
    "있는",
    "한다",
    "합니다",
    "것은",
    "으로",
    "에서",
    "에게",
    "보다",
    "the",
    "and",
    "for",
    "with",
    "that",
    "this",
    "from",
}


def split_paragraphs(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"\n\s*\n", text.strip()) if part.strip()]


def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"[.!?。！？]\s+|\n", text.strip()) if part.strip()]


def count_headings(text: str) -> int:
    markdown_headings = re.findall(r"(?m)^\s{0,3}#{1,6}\s+\S+", text)
    labeled_headings = re.findall(r"(?m)^\s*(문제|해결|특징|근거|FAQ|질문|답변|요약|결론|출처)\s*[:：]", text)
    return len(markdown_headings) + len(labeled_headings)


def count_bullets(text: str) -> int:
    return len(re.findall(r"(?m)^\s*[-*•]\s+\S+", text))


def count_urls(text: str) -> int:
    return len(re.findall(r"https?://\S+|www\.\S+", text))


def count_dates(text: str) -> int:
    patterns = [
        r"\b20\d{2}[-./년]\s?\d{1,2}?",
        r"\b20\d{2}\s?년",
        r"\b\d{1,2}\s?월\s?\d{0,2}\s?일?",
        r"\bQ[1-4]\s?20\d{2}\b",
    ]
    return sum(len(re.findall(pattern, text)) for pattern in patterns)


def count_numbers(text: str) -> int:
    return len(re.findall(r"\d+(?:[.,]\d+)?\s?(?:%|명|개|건|배|원|달러|시간|분|년|월)?", text))


def count_evidence_terms(text: str) -> int:
    lower = text.lower()
    return sum(1 for word in EVIDENCE_WORDS if word.lower() in lower)


def count_faq_signals(text: str) -> int:
    lower = text.lower()
    word_hits = sum(1 for word in FAQ_WORDS if word.lower() in lower)
    question_hits = len(re.findall(r"\?", text))
    return word_hits + question_hits


def time_sensitive_count(text: str) -> int:
    return sum(1 for word in TIME_SENSITIVE_WORDS if word in text)


def tokenize_terms(text: str) -> list[str]:
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9+-]{2,}|[가-힣]{2,}", text)
    return [token for token in tokens if token.lower() not in STOP_WORDS and token not in STOP_WORDS]


def top_terms(text: str, limit: int = 8) -> list[tuple[str, int]]:
    return Counter(tokenize_terms(text)).most_common(limit)


def lexical_diversity(text: str) -> float:
    tokens = tokenize_terms(text)
    if not tokens:
        return 0.0
    return len(set(tokens)) / len(tokens)


def paragraph_focus_score(text: str) -> int:
    paragraphs = split_paragraphs(text)
    if not paragraphs:
        return 35
    sentence_counts = [max(1, len(split_sentences(paragraph))) for paragraph in paragraphs]
    overloaded = sum(1 for count in sentence_counts if count > 4)
    avg_sentences = sum(sentence_counts) / len(sentence_counts)
    score = 90 - overloaded * 18 - max(0, avg_sentences - 3) * 8
    return max(35, min(100, round(score)))


def analyze_text(title: str, body: str) -> dict:
    combined = f"{title}\n{body}".strip()
    paragraphs = split_paragraphs(body)
    sentences = split_sentences(body)
    terms = top_terms(combined)
    return {
        "title_length": len(title.strip()),
        "body_length": len(body.strip()),
        "paragraph_count": len(paragraphs),
        "sentence_count": len(sentences),
        "heading_count": count_headings(body),
        "bullet_count": count_bullets(body),
        "url_count": count_urls(body),
        "date_count": count_dates(combined),
        "number_count": count_numbers(body),
        "evidence_term_count": count_evidence_terms(body),
        "faq_signal_count": count_faq_signals(body),
        "time_sensitive_count": time_sensitive_count(combined),
        "paragraph_focus_score": paragraph_focus_score(body),
        "lexical_diversity": lexical_diversity(combined),
        "top_terms": terms,
    }

