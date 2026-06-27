RULE_RECOMMENDATIONS = {
    "R1": [
        "제목에 브랜드명, 주제, 핵심 대상 중 최소 두 가지를 포함해보세요.",
        "추상적인 표현보다 '누구를 위한 어떤 정보인지'가 드러나는 제목이 좋습니다.",
    ],
    "R2": [
        "2개 이상의 소제목을 추가해 문제, 기능, 근거, FAQ를 분리해보세요.",
        "목록 형태를 사용하면 콘텐츠의 정보 단위가 더 선명해집니다.",
    ],
    "R3": [
        "주요 주장 옆에 출처, 링크, 수치, 조사 기준, 사례 중 하나를 붙여보세요.",
        "연구 목적의 평가에서는 '왜 믿을 수 있는가'가 드러날수록 높은 점수를 받습니다.",
    ],
    "R4": [
        "같은 기능이나 대상을 부를 때 하나의 대표 용어를 정하고 반복 사용해보세요.",
        "브랜드명, 제품명, 핵심 기능명은 표기 방식을 통일하는 것이 좋습니다.",
    ],
    "R5": [
        "한 문단에 여러 주제가 섞여 있다면 기능, 장점, 근거, 예시를 각각 분리해보세요.",
        "긴 문단은 2-4문장 단위로 나누면 구조 점수가 개선됩니다.",
    ],
    "R6": [
        "최신 정보, 업데이트, 가격, 출시, 통계에는 기준 날짜를 함께 작성해보세요.",
        "예: '2026년 6월 기준', '2025년 조사 결과'처럼 시간 기준을 명시합니다.",
    ],
    "R7": [
        "사용자가 실제로 물어볼 법한 질문 2-3개를 FAQ로 추가해보세요.",
        "질문형 소제목을 넣으면 콘텐츠의 의미적 연결이 더 잘 드러납니다.",
    ],
}


DIMENSION_RECOMMENDATIONS = {
    "Clarity": "콘텐츠의 첫 화면에서 주제, 대상, 제공 가치가 바로 읽히도록 정리하세요.",
    "Structure": "소제목과 목록을 사용해 정보의 위계를 명확하게 보여주세요.",
    "Credibility": "출처, 수치, 사례, 업데이트 기준일을 함께 제공해 신뢰 단서를 보강하세요.",
    "Consistency": "브랜드명, 제품명, 핵심 개념의 표기를 하나로 통일하세요.",
    "Freshness": "시간에 민감한 정보에는 기준 날짜와 업데이트 맥락을 붙이세요.",
    "Semantic Richness": "FAQ, 비교 항목, 정의, 관련 개념을 추가해 질문 대응력을 높이세요.",
}


def recommendations_for_rule(rule_id: str) -> list[str]:
    return RULE_RECOMMENDATIONS.get(rule_id, ["해당 규칙의 평가 기준을 더 구체화해보세요."])


def recommendations_for_dimensions(scores: dict[str, int], threshold: int = 70) -> list[str]:
    weak_dimensions = [name for name, score in scores.items() if score < threshold]
    if not weak_dimensions:
        return ["현재 더미 기준에서는 큰 취약 항목이 없습니다. 인터뷰 결과가 나오면 세부 기준으로 다시 점검하세요."]
    return [DIMENSION_RECOMMENDATIONS[name] for name in weak_dimensions]

