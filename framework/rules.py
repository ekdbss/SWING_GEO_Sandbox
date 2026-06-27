from dataclasses import dataclass


@dataclass(frozen=True)
class FrameworkRule:
    id: str
    title: str
    description: str
    dimension: str
    weight: float
    interview_note: str


DIMENSION_WEIGHTS = {
    "Clarity": 0.18,
    "Structure": 0.18,
    "Credibility": 0.18,
    "Consistency": 0.14,
    "Freshness": 0.14,
    "Semantic Richness": 0.18,
}


DEFAULT_RULES = [
    FrameworkRule(
        id="R1",
        title="핵심 주제가 제목에 명확히 드러난다",
        description="콘텐츠가 무엇을 설명하는지 제목만 보고도 파악할 수 있어야 한다.",
        dimension="Clarity",
        weight=0.16,
        interview_note="인터뷰 후에는 현업자가 말한 제목/요약의 중요도를 반영한다.",
    ),
    FrameworkRule(
        id="R2",
        title="Heading을 활용하여 문서가 구조화되어 있다",
        description="소제목, 목록, 단락 구분이 있어 정보 단위를 쉽게 분리할 수 있어야 한다.",
        dimension="Structure",
        weight=0.16,
        interview_note="검색/추천 담당자가 강조한 구조화 단서를 추가할 수 있다.",
    ),
    FrameworkRule(
        id="R3",
        title="주장에 대한 근거 또는 출처가 존재한다",
        description="수치, 링크, 출처, 사례, 조사 근거 등 신뢰를 높이는 단서가 포함되어야 한다.",
        dimension="Credibility",
        weight=0.16,
        interview_note="산업별로 중요한 신뢰 단서가 다르면 이 규칙을 세분화한다.",
    ),
    FrameworkRule(
        id="R4",
        title="같은 개념은 일관된 용어를 사용한다",
        description="동일한 제품, 기능, 대상, 개념을 지나치게 다른 이름으로 부르지 않아야 한다.",
        dimension="Consistency",
        weight=0.13,
        interview_note="브랜드 용어집이나 엔티티 정책이 생기면 이 규칙에 연결한다.",
    ),
    FrameworkRule(
        id="R5",
        title="문단 하나에는 하나의 핵심 주제만 포함한다",
        description="한 문단에 너무 많은 기능, 주장, 대상이 섞이지 않도록 정보 초점을 유지한다.",
        dimension="Structure",
        weight=0.13,
        interview_note="현업 인터뷰에서 확인한 콘텐츠 길이/문단 기준을 반영한다.",
    ),
    FrameworkRule(
        id="R6",
        title="최신 정보에는 날짜가 포함된다",
        description="최신성, 업데이트, 가격, 출시 등 시간에 민감한 정보에는 기준 날짜가 있어야 한다.",
        dimension="Freshness",
        weight=0.13,
        interview_note="날짜가 특히 중요한 산업군이 확인되면 가중치를 조정한다.",
    ),
    FrameworkRule(
        id="R7",
        title="FAQ 또는 질의응답 형태를 포함한다",
        description="사용자가 실제로 물어볼 법한 질문과 답을 포함하면 의미 구조가 더 분명해진다.",
        dimension="Semantic Richness",
        weight=0.13,
        interview_note="인터뷰에서 수집한 실제 질문 패턴을 FAQ 템플릿으로 추가한다.",
    ),
]


def rules_as_records() -> list[dict]:
    return [rule.__dict__ for rule in DEFAULT_RULES]

